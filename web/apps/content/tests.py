"""Tests for the redesigned public homepage and brief inquiry submission."""
import html as html_lib
import json

from django.test import Client, TestCase
from django.urls import reverse

from .data import FAQS, NAV_LINKS, PROCESS_STEPS, SERVICE_HIGHLIGHTS, TRUST_STANDARDS
from .models import QuoteInquiry


class HomepageViewTests(TestCase):
    """Verify the public homepage renders all Part 1 & Part 2 sections and controls."""

    def test_homepage_renders_successfully(self):
        """GET / returns 200 and includes core sections, assets, and interactive widgets."""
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
            "data-service-filter",
            "data-pricing-estimator",
            "data-faq-filter",
            "data-faq-toggle-all",
            'name="csrfmiddlewaretoken"',
            reverse("content:submit_brief"),
        ]
        for marker in required_markers:
            self.assertIn(marker, raw_html)

    def test_homepage_renders_data_driven_sections(self):
        """All configured nav links, services, standards, steps, and FAQs render."""
        response = self.client.get(reverse("content:home"))
        decoded_text = html_lib.unescape(response.content.decode("utf-8"))

        for link in NAV_LINKS:
            self.assertIn(link["label"], decoded_text)
        for service in SERVICE_HIGHLIGHTS:
            self.assertIn(service["title"], decoded_text)
        for standard in TRUST_STANDARDS:
            self.assertIn(standard, decoded_text)
        for step in PROCESS_STEPS:
            self.assertIn(step["title"], decoded_text)
        for faq in FAQS:
            self.assertIn(faq["question"], decoded_text)


class BriefSubmissionTests(TestCase):
    """Verify quote/brief submissions via JSON API and standard form POST."""

    def test_json_brief_submission_creates_inquiry(self):
        """Valid JSON POST persists a QuoteInquiry and returns 201 with reference code."""
        payload = {
            "email": "student@university.edu",
            "subject": "Econometrics",
            "academic_level": QuoteInquiry.AcademicLevel.MASTERS,
            "service_type": QuoteInquiry.ServiceType.STEM,
            "deadline": "3-5 days",
            "estimated_pages": 6,
            "notes": "Panel data regression in R",
        }
        response = self.client.post(
            reverse("content:submit_brief"),
            data=json.dumps(payload),
            content_type="application/json",
            HTTP_ACCEPT="application/json",
        )
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertTrue(data["ok"])
        self.assertTrue(data["reference_code"].startswith("CAH-"))
        self.assertEqual(QuoteInquiry.objects.count(), 1)
        inquiry = QuoteInquiry.objects.first()
        self.assertEqual(inquiry.subject, "Econometrics")
        self.assertEqual(inquiry.estimated_pages, 6)

    def test_json_brief_submission_rejects_invalid_payload(self):
        """Invalid JSON POST returns 400 with field errors and creates no record."""
        payload = {
            "email": "not-an-email",
            "subject": "",
            "academic_level": "undergraduate",
            "service_type": "writing",
            "deadline": "",
            "estimated_pages": 4,
        }
        response = self.client.post(
            reverse("content:submit_brief"),
            data=json.dumps(payload),
            content_type="application/json",
            HTTP_ACCEPT="application/json",
        )
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertFalse(data["ok"])
        self.assertIn("email", data["errors"])
        self.assertIn("subject", data["errors"])
        self.assertIn("deadline", data["errors"])
        self.assertEqual(QuoteInquiry.objects.count(), 0)

    def test_standard_form_post_redirects_with_confirmation(self):
        """Non-JS HTML POST persists inquiry and redirects back to #contact."""
        response = self.client.post(
            reverse("content:submit_brief"),
            data={
                "email": "researcher@college.edu",
                "subject": "Modern European History",
                "academic_level": QuoteInquiry.AcademicLevel.UNDERGRADUATE,
                "service_type": QuoteInquiry.ServiceType.WRITING,
                "deadline": "7+ days",
                "estimated_pages": 5,
                "notes": "Chicago citations",
            },
        )
        self.assertRedirects(response, f"{reverse('content:home')}#contact")
        self.assertEqual(QuoteInquiry.objects.count(), 1)

    def test_brief_submission_rejects_get_and_malformed_json_and_out_of_range_pages(self):
        """Error cases: GET -> 405, invalid JSON -> 400, out-of-range pages -> 400."""
        get_resp = self.client.get(reverse("content:submit_brief"))
        self.assertEqual(get_resp.status_code, 405)

        bad_json_resp = self.client.post(
            reverse("content:submit_brief"),
            data="{broken-json",
            content_type="application/json",
            HTTP_ACCEPT="application/json",
        )
        self.assertEqual(bad_json_resp.status_code, 400)
        self.assertFalse(bad_json_resp.json()["ok"])

        bad_pages_resp = self.client.post(
            reverse("content:submit_brief"),
            data=json.dumps(
                {
                    "email": "student@university.edu",
                    "subject": "Physics",
                    "academic_level": "undergraduate",
                    "service_type": "stem",
                    "deadline": "48 hours",
                    "estimated_pages": 500,
                }
            ),
            content_type="application/json",
            HTTP_ACCEPT="application/json",
        )
        self.assertEqual(bad_pages_resp.status_code, 400)
        self.assertIn("estimated_pages", bad_pages_resp.json()["errors"])


class AccessControlTests(TestCase):
    """Verify access control and CSRF protections on public and admin endpoints."""

    def test_admin_requires_authentication(self):
        """Unauthenticated GET /admin/ redirects to the login page."""
        response = self.client.get("/admin/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response["Location"])

    def test_brief_submission_enforces_csrf(self):
        """POST /brief-request/ without a valid CSRF token returns 403 Forbidden."""
        csrf_client = Client(enforce_csrf_checks=True)
        response = csrf_client.post(
            reverse("content:submit_brief"),
            data=json.dumps(
                {
                    "email": "student@university.edu",
                    "subject": "Biology",
                    "academic_level": "undergraduate",
                    "service_type": "writing",
                    "deadline": "3-5 days",
                    "estimated_pages": 4,
                }
            ),
            content_type="application/json",
            HTTP_ACCEPT="application/json",
        )
        self.assertEqual(response.status_code, 403)
