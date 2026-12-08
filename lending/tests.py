from datetime import datetime, time, timedelta

from django.contrib.auth.models import Group, User
from django.core import mail
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import Reservation, Tool
from .services import cancel_reservation, create_reservation, issue_reservation, return_reservation


def aware_on_saturday(weeks=1, hour=9):
    today = timezone.localdate()
    days = (5 - today.weekday()) % 7 + (7 * weeks)
    day = today + timedelta(days=days)
    return timezone.make_aware(datetime.combine(day, time(hour, 0)))


def previous_saturday(weeks=1, hour=9):
    today = timezone.localdate()
    days_since = (today.weekday() - 5) % 7 + (7 * weeks)
    day = today - timedelta(days=days_since)
    return timezone.make_aware(datetime.combine(day, time(hour, 0)))


class ToolBoxTestCase(TestCase):
    def setUp(self):
        self.member_group = Group.objects.create(name="Mitglied")
        self.volunteer_group = Group.objects.create(name="Freiwillige")
        self.member = User.objects.create_user("member", password="pw", email="member@example.invalid")
        self.other = User.objects.create_user("other", password="pw")
        self.volunteer = User.objects.create_user("volunteer", password="pw")
        self.member.groups.add(self.member_group)
        self.other.groups.add(self.member_group)
        self.volunteer.groups.add(self.volunteer_group)
        self.member.profile.phone = "079 123 45 67"
        self.member.profile.save()
        self.tool = Tool.objects.create(name="Hammer", category="Handwerkzeug")
        self.electric = Tool.objects.create(name="Kreissäge", category="Sägen", tool_type=Tool.Type.ELECTRIC)
        self.start = aware_on_saturday(1, 9)
        self.end = self.start + timedelta(hours=2)

    def reservation(self, member=None, tool=None, start=None, end=None, status=Reservation.Status.RESERVED):
        return Reservation.objects.create(
            member=member or self.member,
            tool=tool or self.tool,
            start_at=start or self.start,
            end_at=end or self.end,
            status=status,
        )

    # T01 / F01: catalogue exposes required tool information, not phone data.
    def test_t01_catalogue_shows_tool_fields(self):
        self.client.force_login(self.member)
        response = self.client.get(reverse("catalogue"))
        self.assertContains(response, "Hammer")
        self.assertContains(response, "Handwerkzeug")
        self.assertNotContains(response, self.member.profile.phone)

    # T02 / F02: inclusive overlap must be rejected and create no row.
    def test_t02_overlapping_reservation_is_rejected(self):
        self.reservation()
        with self.assertRaises(ValidationError):
            create_reservation(member=self.other, tool_id=self.tool.id, start_at=self.end, end_at=self.end + timedelta(hours=1))
        self.assertEqual(Reservation.objects.count(), 1)

    # T03 / F03: seven days is accepted; more than seven days is rejected.
    def test_t03_duration_boundary(self):
        end_at = self.start + timedelta(days=7)
        accepted = create_reservation(member=self.member, tool_id=self.tool.id, start_at=self.start, end_at=end_at)
        self.assertIsNotNone(accepted.pk)
        second_tool = Tool.objects.create(name="Zange", category="Handwerkzeug")
        with self.assertRaises(ValidationError):
            create_reservation(member=self.other, tool_id=second_tool.id, start_at=self.start, end_at=end_at + timedelta(minutes=1))

    # T04 / F03: a fourth simultaneous reservation is rejected.
    def test_t04_more_than_three_simultaneous_reservations_rejected(self):
        tools = [Tool.objects.create(name=f"Werkzeug {n}", category="Test") for n in range(4)]
        for tool in tools[:3]:
            create_reservation(member=self.member, tool_id=tool.id, start_at=self.start, end_at=self.end)
        with self.assertRaises(ValidationError):
            create_reservation(member=self.member, tool_id=tools[3].id, start_at=self.start, end_at=self.end)

    # T05 / F04: non-Saturday and out-of-hours transitions fail.
    def test_t05_depot_time_is_enforced_server_side(self):
        friday = self.start - timedelta(days=1)
        with self.assertRaises(ValidationError):
            create_reservation(member=self.member, tool_id=self.tool.id, start_at=friday, end_at=friday + timedelta(hours=1))
        too_early = self.start.replace(hour=8)
        with self.assertRaises(ValidationError):
            create_reservation(member=self.member, tool_id=self.tool.id, start_at=too_early, end_at=self.end)

    # T06 / F05: damaged tools cannot be reserved.
    def test_t06_damaged_tool_is_not_reservable(self):
        self.tool.condition = Tool.Condition.DAMAGED
        self.tool.save()
        with self.assertRaises(ValidationError):
            create_reservation(member=self.member, tool_id=self.tool.id, start_at=self.start, end_at=self.end)

    # T07 / F06: forged electric-tool request without training is rejected.
    def test_t07_electric_tool_requires_training(self):
        with self.assertRaises(ValidationError):
            create_reservation(member=self.member, tool_id=self.electric.id, start_at=self.start, end_at=self.end)
        self.member.profile.has_electric_training = True
        self.member.profile.save()
        reservation = create_reservation(member=self.member, tool_id=self.electric.id, start_at=self.start, end_at=self.end)
        self.assertIsNotNone(reservation.pk)

    # T08 / F07: electric tool issue requires deposit confirmation.
    def test_t08_electric_issue_requires_deposit(self):
        self.member.profile.has_electric_training = True
        self.member.profile.save()
        reservation = create_reservation(member=self.member, tool_id=self.electric.id, start_at=self.start, end_at=self.end)
        with self.assertRaises(ValidationError):
            issue_reservation(reservation_id=reservation.id, volunteer=self.volunteer, deposit_confirmed=False)
        issued = issue_reservation(reservation_id=reservation.id, volunteer=self.volunteer, deposit_confirmed=True)
        self.assertEqual(issued.status, Reservation.Status.ISSUED)

    # T09 / F08: phone number is visible to volunteers only.
    def test_t09_phone_number_is_role_protected(self):
        self.reservation()
        self.client.force_login(self.member)
        self.assertNotContains(self.client.get(reverse("catalogue")), self.member.profile.phone)
        self.client.force_login(self.volunteer)
        self.assertContains(self.client.get(reverse("volunteer_dashboard")), self.member.profile.phone)

    # T10 / F09: direct foreign cancellation URL returns 403 and changes nothing.
    def test_t10_foreign_cancellation_is_forbidden(self):
        reservation = self.reservation(member=self.other)
        self.client.force_login(self.member)
        response = self.client.post(reverse("cancel", args=[reservation.id]))
        self.assertEqual(response.status_code, 403)
        reservation.refresh_from_db()
        self.assertEqual(reservation.status, Reservation.Status.RESERVED)

    # T11 / F09: cancellation uses POST; GET cannot change state.
    def test_t11_cancellation_get_is_not_allowed(self):
        reservation = self.reservation()
        self.client.force_login(self.member)
        response = self.client.get(reverse("cancel", args=[reservation.id]))
        self.assertEqual(response.status_code, 405)
        reservation.refresh_from_db()
        self.assertEqual(reservation.status, Reservation.Status.RESERVED)

    # T12 / F10: a member cannot open the volunteer dashboard or issue a tool.
    def test_t12_volunteer_actions_are_role_protected(self):
        reservation = self.reservation()
        self.client.force_login(self.member)
        self.assertEqual(self.client.get(reverse("volunteer_dashboard")).status_code, 403)
        self.assertEqual(self.client.post(reverse("issue", args=[reservation.id]), {"deposit_confirmed": True}).status_code, 403)

    # T13 / F11: return stores actor, timestamp, condition and blocks damaged tool.
    def test_t13_return_updates_condition_and_audit_fields(self):
        reservation = self.reservation()
        issue_reservation(reservation_id=reservation.id, volunteer=self.volunteer)
        returned = return_reservation(reservation_id=reservation.id, volunteer=self.volunteer, condition=Tool.Condition.DAMAGED)
        self.assertEqual(returned.status, Reservation.Status.RETURNED)
        self.assertEqual(returned.returned_by, self.volunteer)
        self.assertIsNotNone(returned.returned_at)
        self.tool.refresh_from_db()
        self.assertEqual(self.tool.condition, Tool.Condition.DAMAGED)

    # T14 / F12: the second late return blocks the member for about six months.
    def test_t14_second_late_return_blocks_member(self):
        for index in range(2):
            tool = Tool.objects.create(name=f"Vergangenheit {index}", category="Test")
            start = previous_saturday(index + 1, 9)
            reservation = Reservation.objects.create(member=self.member, tool=tool, start_at=start, end_at=start + timedelta(hours=1), status=Reservation.Status.ISSUED)
            return_reservation(reservation_id=reservation.id, volunteer=self.volunteer, condition=Tool.Condition.GOOD)
        self.member.profile.refresh_from_db()
        self.assertEqual(self.member.profile.late_return_count, 2)
        self.assertGreaterEqual(self.member.profile.blocked_until, timezone.localdate() + timedelta(days=182))
        new_tool = Tool.objects.create(name="Blocktest", category="Test")
        with self.assertRaises(ValidationError):
            create_reservation(member=self.member, tool_id=new_tool.id, start_at=self.start, end_at=self.end)

    # T15 / F14: mobile/accessibility essentials are rendered.
    def test_t15_form_has_labels_and_mobile_viewport(self):
        self.client.force_login(self.member)
        response = self.client.get(reverse("reserve", args=[self.tool.id]))
        self.assertContains(response, 'name="viewport"')
        self.assertContains(response, '<label for="id_start_at">Abholung</label>', html=True)
        self.assertContains(response, '<label for="id_end_at">Rückgabe</label>', html=True)

    # T16 / F02: cancelled reservations no longer block the time range.
    def test_t16_cancelled_reservation_releases_period(self):
        reservation = self.reservation()
        cancel_reservation(reservation_id=reservation.id, member=self.member)
        replacement = create_reservation(member=self.other, tool_id=self.tool.id, start_at=self.start, end_at=self.end)
        self.assertIsNotNone(replacement.pk)


class SeedAndReminderTests(TestCase):
    def test_t17_seed_command_is_idempotent_and_complete(self):
        call_command("seed", verbosity=0)
        call_command("seed", verbosity=0)
        self.assertEqual(Tool.objects.count(), 5)
        self.assertEqual(User.objects.filter(groups__name="Mitglied").count(), 3)
        self.assertEqual(User.objects.filter(groups__name="Freiwillige").count(), 1)
        self.assertEqual(Tool.objects.filter(tool_type=Tool.Type.ELECTRIC).count(), 2)

    @override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
    def test_t18_reminder_is_sent_exactly_once(self):
        group = Group.objects.create(name="Mitglied")
        member = User.objects.create_user("mailmember", password="pw", email="mail@example.invalid")
        member.groups.add(group)
        tool = Tool.objects.create(name="Mailtool", category="Test")
        tomorrow = timezone.localdate() + timedelta(days=1)
        start = timezone.make_aware(datetime.combine(tomorrow - timedelta(days=1), time(9)))
        end = timezone.make_aware(datetime.combine(tomorrow, time(10)))
        Reservation.objects.bulk_create([Reservation(member=member, tool=tool, start_at=start, end_at=end, status=Reservation.Status.ISSUED)])
        call_command("send_reminders", verbosity=0)
        call_command("send_reminders", verbosity=0)
        self.assertEqual(len(mail.outbox), 1)
        reservation = Reservation.objects.get()
        self.assertTrue(reservation.reminder_sent)
