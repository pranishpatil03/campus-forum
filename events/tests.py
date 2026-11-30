from datetime import date, time, timedelta
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.test import TestCase, Client
from django.urls import reverse
from .models import Workshop, WorkshopProposal, Profile

class PortalTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="owner", password="StrongPass123!", email="owner@example.com")
        self.other = User.objects.create_user(username="other", password="StrongPass123!")
        self.valid = dict(title="Django Basics", speaker_name="A. Speaker", session_date=date.today()+timedelta(days=3), start_time=time(10), end_time=time(12), venue="Lab 1", seat_limit=25, description="A practical workshop.")

    def create_workshop(self, **overrides):
        return Workshop.objects.create(**(self.valid | {"created_by": self.user} | overrides))

    def test_workshop_model_rejects_invalid_duration_and_past_date(self):
        item = Workshop(**(self.valid | {"created_by": self.user, "end_time": time(9)}))
        with self.assertRaises(ValidationError): item.full_clean()
        item = Workshop(**(self.valid | {"created_by": self.user, "session_date": date.today()-timedelta(days=1)}))
        with self.assertRaises(ValidationError): item.full_clean()

    def test_home_and_workshop_list_render(self):
        self.create_workshop()
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)
        self.assertContains(self.client.get(reverse("workshop_list")), "Django Basics")

    def test_pagination_shows_five_per_page_and_handles_bad_page(self):
        for i in range(7): self.create_workshop(title=f"Workshop {i}")
        response = self.client.get(reverse("workshop_list"))
        self.assertEqual(len(response.context["page_obj"]), 5)
        self.assertEqual(self.client.get(reverse("workshop_list")+"?page=999").status_code, 200)
        self.assertEqual(self.client.get(reverse("workshop_list")+"?page=abc").status_code, 200)

    def test_authentication_and_create_workshop(self):
        self.assertEqual(self.client.get(reverse("workshop_create")).status_code, 302)
        self.client.login(username="owner", password="StrongPass123!")
        response = self.client.post(reverse("workshop_create"), self.valid)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Workshop.objects.count(), 1)

    def test_only_owner_or_staff_can_edit_or_delete(self):
        item = self.create_workshop()
        self.client.login(username="other", password="StrongPass123!")
        self.client.get(reverse("workshop_update", args=[item.pk]))
        self.assertEqual(self.client.post(reverse("workshop_delete", args=[item.pk])).status_code, 302)
        self.assertTrue(Workshop.objects.filter(pk=item.pk).exists())

    def test_signup_creates_profile_and_login_logout_work(self):
        response = self.client.post(reverse("signup"), {"username":"newuser", "first_name":"New", "email":"new@example.com", "password1":"ValidPass123!", "password2":"ValidPass123!"})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Profile.objects.filter(user__username="newuser").exists())
        self.assertEqual(self.client.get(reverse("profile")).status_code, 200)
        self.client.post(reverse("logout"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_proposal_is_saved_for_logged_in_user(self):
        self.client.login(username="owner", password="StrongPass123!")
        response = self.client.post(reverse("proposal_create"), {"proposed_title":"AI Workshop", "proposed_speaker":"B. Speaker", "preferred_date":(date.today()+timedelta(days=5)).isoformat(), "proposed_venue":"Hall", "expected_seats":20, "details":"Proposal details"})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(WorkshopProposal.objects.count(), 1)
