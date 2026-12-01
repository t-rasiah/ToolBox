"""Datenmodell: Werkzeug, Mitgliederdaten und Reservationen (F01–F12, F17)."""
from django.conf import settings
from django.db import models


class Tool(models.Model):
    # F01/F11: Gesperrte Werkzeuge bleiben im Katalog sichtbar.
    name = models.CharField(max_length=120)
    electric = models.BooleanField(default=False)
    blocked = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Profile(models.Model):
    # F06/F12/F17: Einführung und Telefonnummer gehören zum Benutzerkonto.
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    phone = models.CharField(max_length=40, blank=True)
    instructed = models.BooleanField(default=False)


class Reservation(models.Model):
    # F08/F09: Statuswechsel werden ausschliesslich über geschützte POST-Views vorgenommen.
    class Status(models.TextChoices):
        RESERVED = 'reserved', 'Reserviert'
        ISSUED = 'issued', 'Ausgegeben'
        RETURNED = 'returned', 'Zurückgegeben'
        CANCELLED = 'cancelled', 'Storniert'

    class Condition(models.TextChoices):
        OK = 'ok', 'In Ordnung'
        DAMAGED = 'damaged', 'Beschädigt'
        INCOMPLETE = 'incomplete', 'Unvollständig'

    tool = models.ForeignKey(Tool, on_delete=models.PROTECT)
    member = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    start = models.DateTimeField()
    end = models.DateTimeField()
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.RESERVED)
    deposit = models.BooleanField(default=False)
    condition = models.CharField(max_length=12, choices=Condition.choices, blank=True)
    issued_at = models.DateTimeField(null=True, blank=True)
    returned_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(end__gt=models.F('start')), name='end_after_start')]
