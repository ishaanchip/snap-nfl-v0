from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("games:home"))
        self.assertContains(response, "Georgia Tech vs Duke")
