from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Contact

class ContactViewsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("vinayak", password="test-pass-123")
        self.other = User.objects.create_user("other", password="test-pass-123")
        self.contact = Contact.objects.create(owner=self.user, name="Amma", phone="9999999999")
        Contact.objects.create(owner=self.other, name="Stranger")

    def test_login_required(self):
        self.assertEqual(self.client.get(reverse("contact-list")).status_code, 302)

    def test_list_shows_only_own_contacts(self):
        self.client.login(username="vinayak", password="test-pass-123")
        response = self.client.get(reverse("contact-list"))
        self.assertContains(response, "Amma")
        self.assertNotContains(response, "Stranger")

    def test_create_contact(self):
        self.client.login(username="vinayak", password="test-pass-123")
        self.client.post(reverse("contact-add"), {"name": "Friend", "email": "f@example.com", "phone": "123"})
        self.assertTrue(Contact.objects.filter(owner=self.user, name="Friend").exists())

    def test_search(self):
        self.client.login(username="vinayak", password="test-pass-123")
        response = self.client.get(reverse("contact-list"), {"q": "amma"})
        self.assertContains(response, "Amma")
