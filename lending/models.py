from datetime import time, timedelta

from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    phone = models.CharField("Telefonnummer", max_length=40, blank=True)
    has_electric_training = models.BooleanField("Einführung Elektrowerkzeuge", default=False)
    late_return_count = models.PositiveSmallIntegerField("Verspätete Rückgaben", default=0)
    blocked_until = models.DateField("Gesperrt bis", null=True, blank=True)

    @property
    def is_blocked(self):
        return bool(self.blocked_until and self.blocked_until >= timezone.localdate())

    def __str__(self):
        return self.user.get_username()


class Tool(models.Model):
    class Type(models.TextChoices):
        MANUAL = "manual", "Handwerkzeug"
        ELECTRIC = "electric", "Elektrowerkzeug"

    class Condition(models.TextChoices):
        GOOD = "good", "in Ordnung"
        DAMAGED = "damaged", "beschädigt"
        INCOMPLETE = "incomplete", "unvollständig"

    name = models.CharField(max_length=120)
    category = models.CharField(max_length=80)
    tool_type = models.CharField(max_length=20, choices=Type.choices, default=Type.MANUAL)
    condition = models.CharField(max_length=20, choices=Condition.choices, default=Condition.GOOD)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["category", "name"]

    def __str__(self):
        return self.name


class Reservation(models.Model):
    class Status(models.TextChoices):
        RESERVED = "reserved", "reserviert"
        CANCELLED = "cancelled", "storniert"
        ISSUED = "issued", "ausgegeben"
        RETURNED = "returned", "zurückgegeben"

    member = models.ForeignKey(User, on_delete=models.PROTECT, related_name="reservations")
    tool = models.ForeignKey(Tool, on_delete=models.PROTECT, related_name="reservations")
    start_at = models.DateTimeField("Abholung")
    end_at = models.DateTimeField("Rückgabe")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.RESERVED)
    deposit_confirmed = models.BooleanField("Kaution vorhanden", default=False)
    issued_at = models.DateTimeField(null=True, blank=True)
    issued_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.PROTECT, related_name="issued_reservations")
    returned_at = models.DateTimeField(null=True, blank=True)
    returned_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.PROTECT, related_name="returned_reservations")
    return_condition = models.CharField(max_length=20, choices=Tool.Condition.choices, blank=True)
    reminder_sent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["start_at", "tool__name"]
        constraints = [
            models.CheckConstraint(condition=models.Q(end_at__gte=models.F("start_at")), name="reservation_end_not_before_start"),
        ]

    def __str__(self):
        return f"{self.tool} – {self.member} – {self.start_at:%d.%m.%Y}"

    @staticmethod
    def periods_overlap(start_a, end_a, start_b, end_b):
        """Inclusive overlap: touching endpoints still count as a collision."""
        return start_a <= end_b and end_a >= start_b

    @staticmethod
    def _is_depot_time(value):
        local = timezone.localtime(value) if timezone.is_aware(value) else value
        local_time = local.time().replace(tzinfo=None)
        return local.weekday() == 5 and time(9, 0) <= local_time <= time(12, 0)

    def clean(self):
        errors = {}
        if not self.start_at or not self.end_at:
            return
        if self.end_at < self.start_at:
            errors["end_at"] = "Die Rückgabe darf nicht vor der Abholung liegen."
        if self.end_at - self.start_at > timedelta(days=7):
            errors["end_at"] = "Eine Ausleihe dauert höchstens sieben Kalendertage."
        if not self._is_depot_time(self.start_at) or not self._is_depot_time(self.end_at):
            errors["start_at"] = "Abholung und Rückgabe müssen am Samstag zwischen 09:00 und 12:00 Uhr liegen."
        profile = getattr(self.member, "profile", None) if self.member_id else None
        # Reservation rules apply when a new/active reservation is being saved.
        # Returned and cancelled records remain valid historical evidence.
        if self.status in [self.Status.RESERVED, self.Status.ISSUED]:
            if self.tool_id and self.tool.condition != Tool.Condition.GOOD:
                errors["tool"] = "Beschädigte oder unvollständige Werkzeuge können nicht reserviert werden."
            if profile and profile.is_blocked:
                errors["member"] = f"Das Mitglied ist bis {profile.blocked_until:%d.%m.%Y} gesperrt."
            if self.tool_id and self.tool.tool_type == Tool.Type.ELECTRIC and profile and not profile.has_electric_training:
                errors["tool"] = "Für dieses Elektrowerkzeug fehlt die dokumentierte Einführung."

            active = [self.Status.RESERVED, self.Status.ISSUED]
            if self.tool_id:
                conflicts = Reservation.objects.filter(tool_id=self.tool_id, status__in=active).exclude(pk=self.pk)
                if conflicts.filter(start_at__lte=self.end_at, end_at__gte=self.start_at).exists():
                    errors["tool"] = "Dieses Werkzeug ist im gewählten Zeitraum bereits reserviert."

            if self.member_id:
                own = list(Reservation.objects.filter(member_id=self.member_id, status__in=active).exclude(pk=self.pk))
                periods = [(r.start_at, r.end_at) for r in own] + [(self.start_at, self.end_at)]
                points = {p for period in periods for p in period}
                if any(sum(1 for start, end in periods if start <= point <= end) > 3 for point in points):
                    errors["member"] = "Mehr als drei gleichzeitig aktive Reservationen sind nicht erlaubt."
        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)
