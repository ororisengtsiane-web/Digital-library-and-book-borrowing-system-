from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):

    def test_homepage_loads_successfully(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "library/home.html")
        self.assertTemplateUsed(response, "library/base.html")