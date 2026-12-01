"""Zentrale Geschäftsregeln. Browserdaten sind nicht vertrauenswürdig.
F13 (automatische Mitgliedersperre) und F14 (E-Mail) bewusst nicht umgesetzt.
"""
from datetime import timedelta, time
from django.core.exceptions import ValidationError, PermissionDenied
from django.db import transaction
from django.utils import timezone
from .models import Tool, Profile, Reservation


def role(user, name):
    return user.is_authenticated and user.groups.filter(name=name).exists()


def require_role(user, name):
    if not role(user, name):
        raise PermissionDenied


def opening(dt):
    # F04: Ortszeit Schweiz, Samstag 09:00 bis einschliesslich 12:00.
    local = timezone.localtime(dt)
    return local.weekday() == 5 and time(9) <= local.time() <= time(12)


def validate_period(start, end):
    # F02: maximal sieben lokale Kalendertage; DST verändert diese Regel nicht.
    a, b = timezone.localtime(start), timezone.localtime(end)
    if end <= start or (b.date() - a.date()).days > 7:
        raise ValidationError('Ausleihe muss positiv und höchstens 7 Kalendertage lang sein.')
    if not opening(start) or not opening(end):
        raise ValidationError('Termine nur Samstag, 09:00–12:00 Uhr.')
    if start < timezone.now():
        raise ValidationError('Abholung darf nicht in der Vergangenheit liegen.')


def instructed(user):
    return Profile.objects.filter(user=user, instructed=True).exists()


def overlapping(start, end):
    # F05: Halb offene Intervalle [start, end). Gleiches Ende und neuer Start sind erlaubt.
    # Ausgegebene Werkzeuge ohne Rücknahme bleiben auch nach dem Soll-Ende belegt.
    from django.db.models import Q
    return Reservation.objects.filter(
        Q(status=Reservation.Status.RESERVED, start__lt=end, end__gt=start)
        | Q(status=Reservation.Status.ISSUED, start__lt=end)
    )


@transaction.atomic
def reserve(user, tool_id, start, end):
    require_role(user, 'Mitglied')
    validate_period(start, end)
    tool = Tool.objects.get(pk=tool_id)
    if tool.blocked:
        raise ValidationError('Werkzeug gesperrt.')
    if tool.electric and not instructed(user):
        raise ValidationError('Einführung fehlt.')
    conflicts = overlapping(start, end)
    if conflicts.filter(tool=tool).exists():
        raise ValidationError('Werkzeug ist im Zeitraum bereits belegt.')
    # F03: Anzahl wirklich gleichzeitig belegter Werkzeuge berechnen.
    # Nur Startpunkte innerhalb der neuen Reservation müssen zusätzlich geprüft werden.
    existing = list(conflicts.filter(member=user))
    points = {start} | {r.start for r in existing if start <= r.start < end}
    for point in points:
        count = sum(r.start <= point and (r.status == Reservation.Status.ISSUED or r.end > point) for r in existing)
        if count >= 3:
            raise ValidationError('Maximal drei Werkzeuge gleichzeitig.')
    return Reservation.objects.create(tool=tool, member=user, start=start, end=end)


@transaction.atomic
def cancel(user, pk):
    # F08: Benutzer-ID stammt aus der Session, nie aus dem Formular.
    require_role(user, 'Mitglied')
    r = Reservation.objects.get(pk=pk)
    if r.member_id != user.pk:
        raise PermissionDenied
    if r.status != Reservation.Status.RESERVED:
        raise ValidationError('Nur offene Reservationen können storniert werden.')
    r.status = Reservation.Status.CANCELLED
    r.save(update_fields=['status'])


@transaction.atomic
def issue(user, pk, deposit):
    # F06/F07/F09/F11: Beim tatsächlichen Ausgeben erneut prüfen.
    require_role(user, 'Freiwillige')
    r = Reservation.objects.select_related('tool', 'member').get(pk=pk)
    now = timezone.now()
    if r.status != Reservation.Status.RESERVED or r.tool.blocked:
        raise ValidationError('Ausgabe nicht möglich.')
    if not opening(now) or now < r.start or now >= r.end or timezone.localdate(now) != timezone.localdate(r.start):
        raise ValidationError('Ausgabe nur am vereinbarten Abholsamstag im Depotfenster.')
    if Reservation.objects.filter(tool=r.tool, status=Reservation.Status.ISSUED).exists():
        raise ValidationError('Werkzeug noch nicht zurückgegeben.')
    if Reservation.objects.filter(member=r.member, status=Reservation.Status.ISSUED).count() >= 3:
        raise ValidationError('Mitglied hat bereits drei Werkzeuge ausgeliehen.')
    if r.tool.electric and (not instructed(r.member) or not deposit):
        raise ValidationError('Einführung oder Kaution fehlt.')
    r.deposit = bool(deposit and r.tool.electric)
    r.status = Reservation.Status.ISSUED
    r.issued_at = now
    r.save(update_fields=['deposit','status','issued_at'])


@transaction.atomic
def take_back(user, pk, condition):
    # F10/F11: Auch verspätete tatsächliche Rücknahmen müssen dokumentiert werden können.
    require_role(user, 'Freiwillige')
    r = Reservation.objects.get(pk=pk)
    if r.status != Reservation.Status.ISSUED or condition not in Reservation.Condition.values:
        raise ValidationError('Ungültige Rücknahme.')
    # PDCA/T18: Uhrzeit einmal erfassen; keine Rücknahme vor der Ausgabe erlauben.
    now = timezone.now()
    if r.issued_at is None or now < r.issued_at:
        raise ValidationError('Rücknahmezeit liegt vor der Ausgabe.')
    r.status = Reservation.Status.RETURNED
    r.condition = condition
    r.returned_at = now
    r.save(update_fields=['status','condition','returned_at'])
    if condition != Reservation.Condition.OK:
        Tool.objects.filter(pk=r.tool_id).update(blocked=True)
