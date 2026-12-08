from datetime import timedelta

from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.utils import timezone

from .models import Reservation, Tool


def is_volunteer(user):
    return user.is_authenticated and user.groups.filter(name="Freiwillige").exists()


def is_member(user):
    return user.is_authenticated and user.groups.filter(name="Mitglied").exists()


@transaction.atomic
def create_reservation(*, member, tool_id, start_at, end_at):
    # Locking the tool serialises competing reservations for the same item.
    tool = Tool.objects.select_for_update().get(pk=tool_id)
    reservation = Reservation(member=member, tool=tool, start_at=start_at, end_at=end_at)
    reservation.full_clean()
    reservation.save()
    return reservation


@transaction.atomic
def cancel_reservation(*, reservation_id, member):
    reservation = Reservation.objects.select_for_update().get(pk=reservation_id)
    if reservation.member_id != member.id:
        raise PermissionDenied("Fremde Reservationen dürfen nicht storniert werden.")
    if reservation.status != Reservation.Status.RESERVED:
        raise ValidationError("Nur noch nicht ausgegebene Reservationen können storniert werden.")
    reservation.status = Reservation.Status.CANCELLED
    reservation.save(update_fields=["status"])
    return reservation


@transaction.atomic
def issue_reservation(*, reservation_id, volunteer, deposit_confirmed=False):
    if not is_volunteer(volunteer):
        raise PermissionDenied
    reservation = Reservation.objects.select_for_update().select_related("tool").get(pk=reservation_id)
    if reservation.status != Reservation.Status.RESERVED:
        raise ValidationError("Nur reservierte Werkzeuge können ausgegeben werden.")
    if reservation.tool.tool_type == Tool.Type.ELECTRIC and not deposit_confirmed:
        raise ValidationError("Für Elektrowerkzeuge muss die Kaution bestätigt werden.")
    reservation.deposit_confirmed = bool(deposit_confirmed)
    reservation.status = Reservation.Status.ISSUED
    reservation.issued_at = timezone.now()
    reservation.issued_by = volunteer
    reservation.save()
    return reservation


@transaction.atomic
def return_reservation(*, reservation_id, volunteer, condition):
    if not is_volunteer(volunteer):
        raise PermissionDenied
    reservation = Reservation.objects.select_for_update().select_related("tool", "member__profile").get(pk=reservation_id)
    if reservation.status != Reservation.Status.ISSUED:
        raise ValidationError("Nur ausgegebene Werkzeuge können zurückgenommen werden.")
    if condition not in Tool.Condition.values:
        raise ValidationError("Ein gültiger Zustand ist erforderlich.")
    now = timezone.now()
    reservation.status = Reservation.Status.RETURNED
    reservation.returned_at = now
    reservation.returned_by = volunteer
    reservation.return_condition = condition
    reservation.tool.condition = condition
    reservation.tool.save(update_fields=["condition"])
    if now > reservation.end_at:
        profile = reservation.member.profile
        profile.late_return_count += 1
        if profile.late_return_count >= 2:
            profile.blocked_until = timezone.localdate() + timedelta(days=183)
        profile.save(update_fields=["late_return_count", "blocked_until"])
    reservation.save()
    return reservation
