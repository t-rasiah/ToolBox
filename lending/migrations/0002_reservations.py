# Migration zum erweiterten Datenmodell. Keine echten Mitgliederdaten enthalten.
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [('lending', '0001_initial'), migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='Profile', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('phone', models.CharField(blank=True, max_length=40)),
            ('instructed', models.BooleanField(default=False)),
            ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.CreateModel(name='Reservation', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('start', models.DateTimeField()), ('end', models.DateTimeField()),
            ('status', models.CharField(choices=[('reserved','Reserviert'),('issued','Ausgegeben'),('returned','Zurückgegeben'),('cancelled','Storniert')], default='reserved', max_length=12)),
            ('deposit', models.BooleanField(default=False)),
            ('condition', models.CharField(blank=True, choices=[('ok','In Ordnung'),('damaged','Beschädigt'),('incomplete','Unvollständig')], max_length=12)),
            ('issued_at', models.DateTimeField(blank=True, null=True)), ('returned_at', models.DateTimeField(blank=True, null=True)),
            ('member', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
            ('tool', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='lending.tool')),
        ]),
        migrations.AddConstraint(model_name='reservation', constraint=models.CheckConstraint(condition=models.Q(end__gt=models.F('start')), name='end_after_start')),
    ]
