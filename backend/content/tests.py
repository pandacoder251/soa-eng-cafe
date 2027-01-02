import json
import tempfile
from datetime import date
from unittest.mock import patch

from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import OperationalError
from django.test import SimpleTestCase, override_settings
from django.urls import reverse
from rest_framework.test import APITestCase

from .management.commands.sync_media import match_profile_file
from .models import CoreMember, Event, Founder, Newsletter, Spotlight


class ProfileMediaMatchingTests(SimpleTestCase):
    def test_placeholder_is_replaced_with_unique_member_photo(self):
        files = {
            "profiles/blank_profile.png",
            "profiles/Ansh_Gupta.jpg",
        }

        self.assertEqual(
            match_profile_file(
                "Ansh Gupta",
                "profiles/blank_profile.png",
                files,
            ),
            "profiles/Ansh_Gupta.jpg",
        )

    def test_existing_non_placeholder_photo_is_preserved(self):
        files = {
            "profiles/blank_profile.png",
            "profiles/Ansh_Gupta.jpg",
        }

        self.assertEqual(
            match_profile_file(
                "Another Name",
                "profiles/Ansh_Gupta.jpg",
                files,
            ),
            "profiles/Ansh_Gupta.jpg",
        )

    def test_ambiguous_or_missing_photo_is_not_guessed(self):
        files = {
            "profiles/blank_profile.png",
            "profiles/Ansh_Gupta.jpg",
            "profiles/Ansh_Gupta_copy.jpg",
        }

        self.assertIsNone(
            match_profile_file(
                "Ansh Gupta",
                "profiles/blank_profile.png",
                files,
            )
        )


class HealthCheckTests(APITestCase):
    def test_health_check_reports_database_and_storage_state(self):
        response = self.client.get(
            reverse("health"),
            HTTP_ORIGIN="https://soa-eng-cafe-one.vercel.app",
        )

        self.assertEqual(response.status_code, 200)
        payload = json.loads(response.content)
        self.assertEqual(payload["status"], "ok")
        self.assertEqual(payload["checks"]["database"], "ok")
        self.assertEqual(
            response["Access-Control-Allow-Origin"],
            "https://soa-eng-cafe-one.vercel.app",
        )

    def test_health_check_allows_requested_vercel_hostname(self):
        response = self.client.get(
            reverse("health"),
            HTTP_ORIGIN="https://soa-english-cafe.vercel.app",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response["Access-Control-Allow-Origin"],
            "https://soa-english-cafe.vercel.app",
        )

    @patch(
        "config.health.connection.cursor",
        side_effect=OperationalError("private database detail"),
    )
    def test_health_check_returns_safe_failure_when_database_is_down(self, _):
        response = self.client.get(reverse("health"))

        self.assertEqual(response.status_code, 503)
        payload = json.loads(response.content)
        self.assertEqual(payload["status"], "unhealthy")
        self.assertEqual(
            payload["checks"]["database"],
            "unavailable",
        )
        self.assertNotIn("private database detail", response.content.decode())


class ContentApiTests(APITestCase):
    def setUp(self):
        self.media_directory = tempfile.TemporaryDirectory()
        self.media_override = override_settings(
            MEDIA_ROOT=self.media_directory.name,
        )
        self.media_override.enable()
        CoreMember.objects.all().delete()
        Event.objects.all().delete()
        Founder.objects.all().delete()
        Newsletter.objects.all().delete()
        Spotlight.objects.all().delete()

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
        self.assertNotIn("pdf_url", response.data[0])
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
        self.assertEqual(response["Accept-Ranges"], "bytes")
        self.assertEqual(response["Cache-Control"], "no-store, private")
        self.assertEqual(response["X-Content-Type-Options"], "nosniff")
        self.assertNotIn("X-Frame-Options", response)

    def test_pdf_cannot_be_served_from_the_direct_media_url(self):
        newsletter = Newsletter.objects.create(
            title="Protected issue",
            pdf_file=SimpleUploadedFile(
                "protected.pdf",
                b"%PDF-1.4 test",
                content_type="application/pdf",
            ),
            issue_date=date(2026, 1, 1),
        )

        response = self.client.get(f"/media/{newsletter.pdf_file.name}")

        self.assertEqual(response.status_code, 404)

    def test_non_pdf_media_remains_available_for_inline_display(self):
        founder = Founder.objects.create(
            name="Image profile",
            photo=SimpleUploadedFile(
                "profile.png",
                b"image bytes",
                content_type="image/png",
            ),
        )

        response = self.client.get(f"/media/{founder.photo.name}")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "image/png")
        self.assertEqual(
            b"".join(response.streaming_content),
            b"image bytes",
        )

    def test_newsletter_read_supports_byte_ranges(self):
        pdf_content = b"%PDF-1.4 range test"
        newsletter = Newsletter.objects.create(
            title="Ranged issue",
            pdf_file=SimpleUploadedFile(
                "ranged.pdf",
                pdf_content,
                content_type="application/pdf",
            ),
            issue_date=date(2026, 1, 1),
        )
        url = reverse("newsletter-read", args=[newsletter.pk])

        with patch.object(
            newsletter.pdf_file.storage,
            "open",
            side_effect=AssertionError("Local media backup should be used."),
        ):
            response = self.client.get(url, HTTP_RANGE="bytes=5-10")

        self.assertEqual(response.status_code, 206)
        self.assertEqual(
            response["Content-Range"],
            f"bytes 5-10/{len(pdf_content)}",
        )
        self.assertEqual(response["Content-Length"], "6")
        self.assertEqual(
            b"".join(response.streaming_content),
            pdf_content[5:11],
        )

        suffix_response = self.client.get(url, HTTP_RANGE="bytes=-4")
        self.assertEqual(suffix_response.status_code, 206)
        self.assertEqual(
            b"".join(suffix_response.streaming_content),
            pdf_content[-4:],
        )

        unsatisfiable_response = self.client.get(
            url,
            HTTP_RANGE=f"bytes={len(pdf_content)}-",
        )
        self.assertEqual(unsatisfiable_response.status_code, 416)
        self.assertEqual(
            unsatisfiable_response["Content-Range"],
            f"bytes */{len(pdf_content)}",
        )

    def test_profile_api_returns_only_active_founders(self):
        Founder.objects.create(
            name="Founder",
            photo=SimpleUploadedFile(
                "founder.jpg",
                b"test image",
                content_type="image/jpeg",
            ),
            is_active=True,
        )

        with patch.object(
            Founder._meta.get_field("photo").storage,
            "url",
            return_value="https://storage.example/profiles/founder.jpg",
        ):
            founder_response = self.client.get(reverse("founder-list"))

        self.assertEqual(founder_response.status_code, 200)
        self.assertEqual(len(founder_response.data), 1)
        self.assertEqual(founder_response.data[0]["name"], "Founder")
        self.assertEqual(
            founder_response.data[0]["photo_url"],
            "http://testserver/media/profiles/founder.jpg",
        )

    def test_event_api_returns_only_published_events(self):
        Event.objects.create(
            title="Live event",
            description="Live now.",
            category=Event.Category.SPECIAL,
            status=Event.Status.LIVE,
            start_date=date(2026, 12, 11),
            order=2,
            is_published=True,
        )
        Event.objects.create(
            title="Draft event",
            description="Not public.",
            category=Event.Category.INTERNALS,
            status=Event.Status.UPCOMING,
            start_date=date(2026, 12, 12),
            order=1,
            is_published=False,
        )
        Event.objects.create(
            title="First by order",
            description="Appears first.",
            category=Event.Category.SPECIAL,
            status=Event.Status.UPCOMING,
            start_date=date(2026, 12, 13),
            order=1,
            is_published=True,
        )

        response = self.client.get(reverse("event-list"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)
        self.assertEqual(response.data[0]["title"], "First by order")
        self.assertEqual(response.data[1]["title"], "Live event")
        self.assertEqual(response.data[0]["start_date"], "2026-12-13")
        self.assertNotIn("start_at", response.data[0])

    def test_core_member_api_returns_session_and_photo(self):
        CoreMember.objects.create(
            name="Core Member",
            role="Creative Lead",
            quote="Create with purpose.",
            photo=SimpleUploadedFile(
                "core.jpg",
                b"test image",
                content_type="image/jpeg",
            ),
            session="2026-2027",
            is_active=True,
        )

        response = self.client.get(reverse("core-member-list"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "Core Member")
        self.assertEqual(response.data[0]["session"], "2026-2027")
        self.assertTrue(response.data[0]["photo_url"].endswith(".jpg"))

    def test_team_api_labels_content_team_category_as_core_member(self):
        response = self.client.get(reverse("team"))

        self.assertEqual(response.status_code, 200)
        content_team = next(
            category for category in response.data
            if category["id"] == "content team"
        )
        self.assertEqual(content_team["name"], "Core Member")

    def test_site_content_and_seasonal_endpoints(self):
        response = self.client.get(reverse("site-content"))
        seasonal_response = self.client.get(reverse("seasonal"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            set(response.data),
            {
                "seasonal",
                "newsletters",
                "founders",
                "core_members",
                "events",
                "spotlights",
            },
        )
        self.assertIn(
            response.data["seasonal"]["season"],
            {"winter", "spring", "summer", "autumn"},
        )

        self.assertEqual(seasonal_response.status_code, 200)
        self.assertEqual(
            seasonal_response.data["season"],
            response.data["seasonal"]["season"],
        )

    def test_spotlight_api_returns_only_published_items(self):
        Spotlight.objects.create(
            name="Published spotlight",
            achievement="Outstanding achievement.",
            photo=SimpleUploadedFile(
                "spotlight.jpg",
                b"test image",
                content_type="image/jpeg",
            ),
            order=1,
            is_published=True,
        )
        Spotlight.objects.create(
            name="Draft spotlight",
            achievement="Not public.",
            photo=SimpleUploadedFile(
                "draft.jpg",
                b"test image",
                content_type="image/jpeg",
            ),
            order=2,
            is_published=False,
        )

        response = self.client.get(reverse("spotlight-list"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "Published spotlight")
        self.assertEqual(
            response.data[0]["achievement"],
            "Outstanding achievement.",
        )
