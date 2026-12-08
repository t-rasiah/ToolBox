from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand

from lending.models import Tool


class Command(BaseCommand):
    help = "Erstellt reproduzierbare Demo-Benutzer und mindestens fünf Werkzeuge."

    def handle(self, *args, **options):
        member_group, _ = Group.objects.get_or_create(name="Mitglied")
        volunteer_group, _ = Group.objects.get_or_create(name="Freiwillige")
        password = "ToolBoxDemo2026!"
        users = [
            ("mitglied1", "Mia", "Meier", "079 111 11 11", True, member_group),
            ("mitglied2", "Noah", "Müller", "079 222 22 22", False, member_group),
            ("mitglied3", "Lina", "Lehmann", "079 333 33 33", False, member_group),
            ("freiwillig1", "Franz", "Freiwillig", "079 999 99 99", True, volunteer_group),
        ]
        for username, first, last, phone, training, group in users:
            user, _ = User.objects.get_or_create(username=username, defaults={"first_name": first, "last_name": last, "email": f"{username}@example.invalid"})
            user.first_name, user.last_name = first, last
            user.set_password(password)
            user.save()
            user.groups.set([group])
            user.profile.phone = phone
            user.profile.has_electric_training = training
            user.profile.save()
        tools = [
            ("Akkuschrauber", "Bohren", Tool.Type.ELECTRIC, "18V mit zwei Akkus"),
            ("Kreissäge", "Sägen", Tool.Type.ELECTRIC, "Nur mit Einführung"),
            ("Hammer", "Handwerkzeug", Tool.Type.MANUAL, "500 g"),
            ("Steckschlüsselsatz", "Handwerkzeug", Tool.Type.MANUAL, "8–32 mm"),
            ("Wasserwaage", "Messen", Tool.Type.MANUAL, "80 cm"),
        ]
        for name, category, tool_type, description in tools:
            Tool.objects.update_or_create(name=name, defaults={"category": category, "tool_type": tool_type, "description": description, "condition": Tool.Condition.GOOD})
        self.stdout.write(self.style.SUCCESS("Seed-Daten erstellt/aktualisiert: 5 Werkzeuge, 3 Mitglieder, 1 freiwillige Person."))
