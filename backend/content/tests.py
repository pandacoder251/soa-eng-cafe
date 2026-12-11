import tempfile
from datetime import date, datetime

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import override_settings
from django.urls import reverse
from rest_framework.test import APITestCase

from django.utils import timezone

from .models import CrewMember, Event, Founder, Newsletter


class ContentApiTests(APITestCase):
    def setUp(self):
        self.media_directory = tempfile.TemporaryDirectory()
        self.media_override = override_settings(
            MEDIA_ROOT=self.media_directory.name,
        )
        self.media_override.enable()

    def tearDown(self):
        self.media_override.disable()
        self.media_directory.cleanup()

    def test_newsletter_api_returns_only_published_files(self):
        Newsletter.objects.create(
            title="Published issue",
            pdf_file=SimpleUploadedFile(
                "published.pdf",
                b"%PDF-1.4 test",
                content_type="application/pdf",
            ),
            issue_date=date(2026, 1, 1),
            is_published=True,
        )
        Newsletter.objects.create(
            title="Draft issue",
            pdf_file=SimpleUploadedFile(
                "draft.pdf",
                b"%PDF-1.4 test",
                content_type="application/pdf",
            ),
            issue_date=date(2026, 2, 1),
            is_published=False,
        )

        response = self.client.get(reverse("newsletter-list"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["title"], "Published issue")
        self.assertTrue(response.data[0]["pdf_url"].endswith(".pdf"))
        self.assertIn("/read/", response.data[0]["read_url"])

    def test_newsletter_read_endpoint_is_inline_and_frameable(self):
        newsletter = Newsletter.objects.create(
            title="Readable issue",
            pdf_file=SimpleUploadedFile(
                "readable.pdf",
                b"%PDF-1.4 test",
                content_type="application/pdf",
            ),
            issue_date=date(2026, 1, 1),
        )

        response = self.client.get(
            reverse("newsletter-read", args=[newsletter.pk]),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")
        self.assertIn("inline", response["Content-Disposition"])
        self.assertNotIn("X-Frame-Options", response)

    def test_profile_apis_return_only_active_profiles(self):
        photo = SimpleUploadedFile(
            "profile.jpg",
            b"test image",
            content_type="image/jpeg",
        )
        CrewMember.objects.create(
            name="Active Crew",
            role="Editor",
            quote="Words matter.",
            photo=photo,
            is_active=True,
        )
        CrewMember.objects.create(
            name="Hidden Crew",
            role="Editor",
            quote="Hidden.",
            photo=SimpleUploadedFile(
                "hidden.jpg",
                b"test image",
                content_type="image/jpeg",
            ),
            is_active=False,
        )
        Founder.objects.create(
            name="Founder",
            role="Founder",
            quote="Lead with language.",
            photo=SimpleUploadedFile(
                "founder.jpg",
                b"test image",
                content_type="image/jpeg",
            ),
            is_active=True,
        )

        crew_response = self.client.get(reverse("crew-list"))
        founder_response = self.client.get(reverse("founder-list"))

        self.assertEqual(crew_response.status_code, 200)
        self.assertEqual(len(crew_response.data), 1)
        self.assertEqual(crew_response.data[0]["name"], "Active Crew")
        self.assertTrue(crew_response.data[0]["photo_url"].endswith(".jpg"))

        self.assertEqual(founder_response.status_code, 200)
        self.assertEqual(len(founder_response.data), 1)
        self.assertEqual(founder_response.data[0]["name"], "Founder")

    def test_event_api_returns_only_published_events(self):
        Event.objects.create(
            title="Live event",
            description="Live now.",
            category=Event.Category.SPECIAL,
            status=Event.Status.LIVE,
            start_at=timezone.make_aware(datetime(2026, 12, 11, 18)),
            is_published=True,
        )
        Event.objects.create(
            title="Draft event",
            description="Not public.",
            category=Event.Category.INTERNALS,
            status=Event.Status.UPCOMING,
            start_at=timezone.make_aware(datetime(2026, 12, 12, 18)),
            is_published=False,
        )

        response = self.client.get(reverse("event-list"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["title"], "Live event")
        self.assertEqual(response.data[0]["status"], "live")
