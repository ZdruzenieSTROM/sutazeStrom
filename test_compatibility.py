"""Render actual Bootstrap 4 forms after the crispy-forms upgrade."""
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class BootstrapCompatibilityTests(TestCase):
    def test_staff_form_renders(self):
        user = get_user_model().objects.create_user('staff', is_staff=True)
        self.client.force_login(user)
        response = self.client.get(reverse('competition:initialize'))
        self.assertContains(response, '<form')
        self.assertContains(response, 'form-control')
