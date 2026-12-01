"""KI-generierte Referenztests. Test-IDs siehe doku/Testprotokoll.md."""
from datetime import datetime, timedelta
from unittest.mock import patch
from zoneinfo import ZoneInfo
from django.contrib.auth.models import Group, User
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Tool, Profile, Reservation
from . import services


class ToolBoxTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        member = Group.objects.create(name='Mitglied')
        volunteer = Group.objects.create(name='Freiwillige')
        cls.a = User.objects.create_user('a')
        cls.b = User.objects.create_user('b')
        cls.v = User.objects.create_user('v')
        cls.a.groups.add(member)
        cls.b.groups.add(member)
        cls.v.groups.add(volunteer)
        Profile.objects.create(user=cls.a, instructed=True, phone='TEST-PRIVATE-123')
        Profile.objects.create(user=cls.b)
        cls.tools = [Tool.objects.create(name=f'Tool {n}', electric=n==4) for n in range(5)]
        today = timezone.localdate()
        day = today + timedelta(days=(5-today.weekday()) % 7 + 7)
        cls.start = datetime.combine(day, datetime.min.time(), tzinfo=ZoneInfo('Europe/Zurich')).replace(hour=10)
        cls.end = cls.start + timedelta(days=7)

    def reserve(self, user=None, tool=None):
        return services.reserve(user or self.a, (tool or self.tools[0]).pk, self.start, self.end)

    # Referenz-Testfall T01 (siehe Testprotokoll).
    def test_T01_three_allowed(self):
        for tool in self.tools[:3]: self.reserve(tool=tool)
        self.assertEqual(Reservation.objects.count(),3)

    # Referenz-Testfall T02 (siehe Testprotokoll).
    def test_T02_fourth_denied(self):
        for tool in self.tools[:3]: self.reserve(tool=tool)
        with self.assertRaises(ValidationError): self.reserve(tool=self.tools[3])
        self.assertEqual(Reservation.objects.count(),3)

    # Referenz-Testfall T03 (siehe Testprotokoll).
    def test_T03_adjacent_allowed(self):
        self.reserve()
        services.reserve(self.b,self.tools[0].pk,self.end,self.end+timedelta(days=7))
        self.assertEqual(Reservation.objects.count(),2)

    # Referenz-Testfall T04 (siehe Testprotokoll).
    def test_T04_overlap_denied(self):
        self.reserve()
        with self.assertRaises(ValidationError): self.reserve(user=self.b)
        self.assertEqual(Reservation.objects.count(),1)

    # Referenz-Testfall T05 (siehe Testprotokoll).
    def test_T05_introduction_allowed(self):
        self.reserve(tool=self.tools[4])
        self.assertEqual(Reservation.objects.count(),1)

    # Referenz-Testfall T06 (siehe Testprotokoll).
    def test_T06_introduction_missing(self):
        self.client.force_login(self.b)
        response = self.client.post(reverse('booking',args=[self.tools[4].pk]),{'start':self.start.strftime('%Y-%m-%dT%H:%M'),'end':self.end.strftime('%Y-%m-%dT%H:%M')})
        self.assertContains(response,'Einführung fehlt')
        self.assertEqual(Reservation.objects.count(),0)

    # Referenz-Testfall T07 (siehe Testprotokoll).
    def test_T07_own_cancel(self):
        r = self.reserve()
        self.client.force_login(self.a)
        self.assertEqual(self.client.post(reverse('cancel',args=[r.pk])).status_code,302)
        r.refresh_from_db(); self.assertEqual(r.status,'cancelled')

    # Referenz-Testfall T08 (siehe Testprotokoll).
    def test_T08_foreign_cancel(self):
        r = self.reserve()
        self.client.force_login(self.b)
        url = reverse('cancel',args=[r.pk])
        self.assertEqual(self.client.get(url).status_code,405)
        self.assertEqual(self.client.post(url).status_code,403)
        r.refresh_from_db(); self.assertEqual(r.status,'reserved')

    # Referenz-Testfall T09 (siehe Testprotokoll).
    def test_T09_volunteer_issue(self):
        r = self.reserve()
        self.client.force_login(self.v)
        with patch('lending.services.timezone.now',return_value=self.start):
            self.client.post(reverse('issue',args=[r.pk]))
        r.refresh_from_db(); self.assertEqual(r.status,'issued')

    # Referenz-Testfall T10 (siehe Testprotokoll).
    def test_T10_member_issue_denied(self):
        r = self.reserve()
        self.client.force_login(self.a)
        self.assertEqual(self.client.post(reverse('issue',args=[r.pk])).status_code,403)
        r.refresh_from_db(); self.assertEqual(r.status,'reserved')

    # Referenz-Testfall T11 (siehe Testprotokoll).
    def test_T11_good_return_releases(self):
        r = self.reserve()
        with patch('lending.services.timezone.now',return_value=self.start): services.issue(self.v,r.pk,False)
        with patch('lending.services.timezone.now',return_value=self.end): services.take_back(self.v,r.pk,'ok')
        self.assertFalse(Tool.objects.get(pk=r.tool_id).blocked)

    # Referenz-Testfall T12 (siehe Testprotokoll).
    def test_T12_damaged_return_blocks(self):
        r = self.reserve()
        with patch('lending.services.timezone.now',return_value=self.start): services.issue(self.v,r.pk,False)
        with patch('lending.services.timezone.now',return_value=self.end): services.take_back(self.v,r.pk,'damaged')
        self.assertTrue(Tool.objects.get(pk=r.tool_id).blocked)
        with self.assertRaises(ValidationError): services.reserve(self.b,r.tool_id,self.end+timedelta(days=7),self.end+timedelta(days=14))

    # Referenz-Testfall T13 (siehe Testprotokoll).
    def test_T13_volunteer_introduction(self):
        self.client.force_login(self.v)
        self.client.post(reverse('introduction',args=[self.b.pk]))
        self.assertTrue(Profile.objects.get(user=self.b).instructed)

    # Referenz-Testfall T14 (siehe Testprotokoll).
    def test_T14_member_self_introduction_denied(self):
        self.client.force_login(self.b)
        self.assertEqual(self.client.post(reverse('introduction',args=[self.b.pk])).status_code,403)
        self.assertFalse(Profile.objects.get(user=self.b).instructed)

    # Referenz-Testfall T15 (siehe Testprotokoll).
    def test_T15_phone_private(self):
        self.reserve(); self.client.force_login(self.b)
        self.assertEqual(self.client.get(reverse('depot')).status_code,403)
        self.assertNotContains(self.client.get(reverse('catalog')),'TEST-PRIVATE-123')

    # Referenz-Testfall T16 (siehe Testprotokoll).
    def test_T16_deposit_required(self):
        r=self.reserve(tool=self.tools[4])
        with patch('lending.services.timezone.now',return_value=self.start):
            with self.assertRaises(ValidationError): services.issue(self.v,r.pk,False)
            services.issue(self.v,r.pk,True)
        r.refresh_from_db(); self.assertTrue(r.deposit)

    # Referenz-Testfall T17 (siehe Testprotokoll).
    def test_T17_duration(self):
        with self.assertRaises(ValidationError): services.reserve(self.a,self.tools[0].pk,self.start,self.end+timedelta(days=7))

    # Referenz-Testfall T18 (siehe Testprotokoll).
    def test_T18_return_before_issue_denied(self):
        r=self.reserve()
        with patch('lending.services.timezone.now',return_value=self.start): services.issue(self.v,r.pk,False)
        with patch('lending.services.timezone.now',return_value=self.start-timedelta(minutes=1)):
            with self.assertRaises(ValidationError): services.take_back(self.v,r.pk,'ok')
        r.refresh_from_db(); self.assertEqual(r.status,'issued'); self.assertIsNone(r.returned_at)

    # Referenz-Testfall T19 (siehe Testprotokoll).
    def test_T19_late_return_recorded(self):
        r=self.reserve()
        with patch('lending.services.timezone.now',return_value=self.start): services.issue(self.v,r.pk,False)
        late=self.end+timedelta(days=1)
        with patch('lending.services.timezone.now',return_value=late): services.take_back(self.v,r.pk,'ok')
        r.refresh_from_db(); self.assertEqual(r.status,'returned'); self.assertEqual(r.returned_at,late)
