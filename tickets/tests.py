from django.contrib.auth import get_user_model
from django.db.models import ProtectedError
from django.test import TestCase
from django.urls import reverse
from .models import Category, Ticket


class TicketTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = get_user_model().objects.create_user("staff1", password="Test-only-72")
        cls.other = get_user_model().objects.create_user("student1")
        cls.category = Category.objects.create(name="Network")
        cls.ticket = Ticket.objects.create(title="Wi-Fi outage", description="Lab 3",
                                           reporter=cls.owner, category=cls.category)
        cls.edit = reverse("ticket_edit", args=[cls.ticket.pk])
        cls.data = {"title": "Slow Wi-Fi", "description": "Library", "priority": "High",
                    "category": cls.category.pk, "reporter": cls.other.pk}

    def test_login_required(self):
        for url in ["/", "/tickets/new/", self.ticket.get_absolute_url(), self.edit]:
            self.assertRedirects(self.client.get(url), "/accounts/login/?next=" + url)

    def test_login_and_logout(self):
        response = self.client.post(reverse("login"), {"username": "staff1", "password": "Test-only-72"})
        self.assertRedirects(response, "/")
        self.assertContains(self.client.get("/"), "Log out")
        self.assertRedirects(self.client.post(reverse("logout")), reverse("login"))

    def test_create_and_validate(self):
        self.client.force_login(self.owner)
        url = reverse("ticket_create")
        self.assertContains(self.client.get(url), "csrfmiddlewaretoken")
        self.assertContains(self.client.post(url, dict(self.data, title=" pc ")), "at least 5")
        self.assertEqual(Ticket.objects.count(), 1)
        response = self.client.post(url, self.data)
        new = Ticket.objects.latest("pk")
        self.assertEqual(new.reporter, self.owner)
        self.assertRedirects(response, new.get_absolute_url())
        self.assertEqual(self.client.get("/").context["ticket_list"][0], new)

    def test_non_reporter(self):
        self.client.force_login(self.other)
        self.assertNotContains(self.client.get(self.ticket.get_absolute_url()), self.edit)
        self.assertEqual(self.client.get(self.edit).status_code, 403)
        self.assertEqual(self.client.post(self.edit, self.data).status_code, 403)
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.title, "Wi-Fi outage")

    def test_reporter(self):
        self.client.force_login(self.owner)
        self.assertContains(self.client.get(self.ticket.get_absolute_url()), self.edit)
        self.assertEqual(self.client.get(self.edit).status_code, 200)
        self.assertRedirects(self.client.post(self.edit, self.data), self.ticket.get_absolute_url())
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.title, "Slow Wi-Fi")
        self.assertEqual(self.ticket.reporter, self.owner)

    def test_relations_and_empty_list(self):
        self.assertEqual(self.ticket.priority, "Medium")
        with self.assertRaises(ProtectedError):
            self.category.delete()
        self.owner.delete()
        self.client.force_login(self.other)
        self.assertContains(self.client.get("/"), "No tickets yet.")

    def test_signup(self):
        url = reverse("signup")
        self.assertContains(self.client.get(reverse("login")), url)
        self.assertContains(self.client.get(url), "Create account")
        data = {"username": "newstudent", "password1": "Sample-Pass-496",
                "password2": "Sample-Pass-496", "is_staff": "1", "is_superuser": "1"}
        self.assertRedirects(self.client.post(url, data), "/")
        account = get_user_model().objects.get(username="newstudent")
        self.assertFalse(account.is_staff or account.is_superuser)
        self.assertEqual(int(self.client.session["_auth_user_id"]), account.pk)
        self.assertEqual(self.client.get(self.edit).status_code, 403)

    def test_invalid_signup(self):
        url = reverse("signup")
        data = {"username": "staff1", "password1": "Sample-Pass-496", "password2": "different"}
        response = self.client.post(url, data)
        self.assertIn("username", response.context["form"].errors)
        self.assertIn("password2", response.context["form"].errors)
        self.assertEqual(get_user_model().objects.count(), 2)

    def test_signup_duplicate_after_validation(self):
        from django.test import RequestFactory
        from .forms import SignUpForm
        from .views import SignUp

        data = {"username": "simultaneous", "password1": "Example-pass-734",
                "password2": "Example-pass-734"}
        form = SignUpForm(data)
        self.assertTrue(form.is_valid())
        account = get_user_model().objects.create_user(data["username"])
        view = SignUp()
        view.setup(RequestFactory().post(reverse("signup"), data))
        view.object = None
        response = view.form_valid(form)
        response.render()
        self.assertContains(response, "This username is taken")
        self.assertEqual(get_user_model().objects.get(username=data["username"]), account)

    def test_existing_name_is_case_insensitive(self):
        response = self.client.post(reverse("signup"), {
            "username": "STAFF1", "password1": "Sample-Pass-496", "password2": "Sample-Pass-496"
        })
        self.assertContains(response, "This username is taken")
        self.assertNotIn("_auth_user_id", self.client.session)
