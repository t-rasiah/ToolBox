from datetime import timedelta

from django.core.mail import send_mail
from django.core.management.base import BaseCommand
from django.utils import timezone

from lending.models import Reservation


class Command(BaseCommand):
    help = "Sendet genau eine Erinnerung für morgen fällige, ausgegebene Reservationen."

    def handle(self, *args, **options):
        tomorrow = timezone.localdate() + timedelta(days=1)
        qs = Reservation.objects.select_related("member", "tool").filter(
            status=Reservation.Status.ISSUED,
            reminder_sent=False,
            end_at__date=tomorrow,
        )
        count = 0
        for reservation in qs:
            if reservation.member.email:
                # Claim the reminder atomically before sending. A second worker
                # gets an update count of 0 and therefore sends no duplicate.
                claimed = Reservation.objects.filter(pk=reservation.pk, reminder_sent=False).update(reminder_sent=True)
                if not claimed:
                    continue
                send_mail(
                    "ToolBox: Rückgabe morgen",
                    f"Bitte {reservation.tool.name} morgen zwischen 09:00 und 12:00 Uhr zurückbringen.",
                    None,
                    [reservation.member.email],
                )
                count += 1
        self.stdout.write(self.style.SUCCESS(f"{count} Erinnerung(en) gesendet."))
