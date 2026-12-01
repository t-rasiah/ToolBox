from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from lending.models import Tool

class Command(BaseCommand):
    help = 'Lokale Beispieldaten erzeugen'
    def handle(self, *args, **options):
        for role, names in [('Mitglied', ['mitglied1','mitglied2','mitglied3']), ('Freiwillige',['freiwillig1'])]:
            group, _ = Group.objects.get_or_create(name=role)
            for name in names:
                user, created = User.objects.get_or_create(username=name)
                if created:
                    user.set_password('ToolBoxDemo2026!')
                    user.save()
                user.groups.add(group)
        for name, electric in [('Bohrmaschine', True), ('Kreissäge', True), ('Hammer', False), ('Zange', False), ('Schaufel', False)]:
            Tool.objects.get_or_create(name=name, defaults={'electric':electric})
        self.stdout.write(self.style.SUCCESS('Beispieldaten vorhanden.'))
