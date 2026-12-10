"""Tests for the Part 1 Homepage Redesign."""
import html as html_lib

from django.test import TestCase
from django.urls import reverse

from .data import FAQS, NAV_LINKS, PROCESS_STEPS, SERVICE_HIGHLIGHTS


class HomepageViewTests(TestCase):
    """Verify the public homepage renders all Part 1 sections and navigation."""

    def test_homepage_renders_successfully(self):
        """GET / returns 200 and includes core Part 1 homepage sections and assets."""
        response = self.client.get(reverse("content:home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "content/home.html")

        raw_html = response.content.decode("utf-8")
        required_markers = [
            "Class Assignment Help",
            "Request Assignment Help",
            "/static/css/main.css",
            "/static/js/main.js",
            'id="home"',
            'id="services"',
            'id="trust"',
            'id="process"',
            'id="pricing"',
            'id="faqs"',
            'id="contact"',
            'aria-expanded="true"',
        ]
        for marker in required_markers:
            self.assertIn(marker, raw_html)

    def test_homepage_renders_data_driven_sections(self):
        """All configured nav links, services, process steps, and FAQs render."""
        response = self.client.get(reverse("content:home"))
        decoded_text = html_lib.unescape(response.content.decode("utf-8"))

        for link in NAV_LINKS:
            self.assertIn(link["label"], decoded_text)
        for service in SERVICE_HIGHLIGHTS:
            self.assertIn(service["title"], decoded_text)
        for step in PROCESS_STEPS:
            self.assertIn(step["title"], decoded_text)
        for faq in FAQS:
            self.assertIn(faq["question"], decoded_text)
