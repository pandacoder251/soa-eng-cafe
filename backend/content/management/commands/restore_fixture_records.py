import json
import re
from datetime import date
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage
from django.core.management.base import BaseCommand

from content.models import Founder, Newsletter, Spotlight


def normalize(value):
    return re.sub(r"[^a-z0-9]", "", value.casefold())


def normalize_pdf_path(value):
    return normalize(Path(value).stem)


class Command(BaseCommand):
    help = (
        "Safely restore missing newsletter, site founder, and spotlight records "
        "from the local production fixture."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--fixture",
            default=str(Path(settings.BASE_DIR) / "production-fixture.json"),
            help="Path to the local production fixture.",
        )
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Report changes without uploading media or creating records.",
        )

    def handle(self, *args, **options):
        fixture_path = Path(options["fixture"])
        dry_run = options["dry_run"]
        source_root = Path(settings.BASE_DIR) / "media"

        if not fixture_path.is_file():
            raise FileNotFoundError(f"Fixture not found: {fixture_path}")

        with fixture_path.open("r", encoding="utf-8") as fixture_file:
            fixture = json.load(fixture_file)

        created = 0
        skipped = 0
        failed = 0

        existing_newsletters = list(Newsletter.objects.all())
        existing_founders = list(Founder.objects.all())
        existing_spotlights = list(Spotlight.objects.all())

        for entry in fixture:
            model = entry.get("model")
            fields = entry.get("fields", {})
            try:
                if model == "content.newsletter":
                    created, skipped, failed = self.restore_newsletter(
                        fields,
                        existing_newsletters,
                        source_root,
                        dry_run,
                        created,
                        skipped,
                        failed,
                    )
                elif model == "content.founder":
                    created, skipped, failed = self.restore_founder(
                        fields,
                        existing_founders,
                        source_root,
                        dry_run,
                        created,
                        skipped,
                        failed,
                    )
                elif model == "content.spotlight":
                    created, skipped, failed = self.restore_spotlight(
                        fields,
                        existing_spotlights,
                        source_root,
                        dry_run,
                        created,
                        skipped,
                        failed,
                    )
            except Exception as error:
                failed += 1
                self.stderr.write(
                    f"FAILED {model} {fields.get('name') or fields.get('title')}: "
                    f"{error}"
                )

        action = "WOULD CREATE" if dry_run else "CREATED"
        self.stdout.write(
            self.style.SUCCESS(
                f"{action}={created}, skipped={skipped}, failed={failed}"
            )
        )

    def upload_media(self, name, source_root, dry_run):
        if default_storage.exists(name):
            return name
        source = source_root / name
        if not source.is_file():
            raise FileNotFoundError(f"Source media missing: {name}")
        if dry_run:
            self.stdout.write(f"WOULD UPLOAD {name}")
            return name
        with source.open("rb") as source_file:
            return default_storage.save(name, File(source_file))

    def restore_newsletter(
        self,
        fields,
        existing,
        source_root,
        dry_run,
        created,
        skipped,
        failed,
    ):
        title = fields["title"]
        issue_date = date.fromisoformat(fields["issue_date"])
        pdf_path = fields["pdf_file"]
        normalized_pdf = normalize_pdf_path(pdf_path)
        duplicate = any(
            normalize_pdf_path(item.pdf_file.name) == normalized_pdf
            or (
                normalize(item.title) == normalize(title)
                and item.issue_date == issue_date
            )
            for item in existing
        )
        if duplicate:
            skipped += 1
            self.stdout.write(f"SKIP Newsletter {title}")
            return created, skipped, failed

        pdf_path = self.upload_media(pdf_path, source_root, dry_run)
        thumbnail_path = fields.get("thumbnail", "")
        if thumbnail_path:
            thumbnail_path = self.upload_media(
                thumbnail_path,
                source_root,
                dry_run,
            )
        if dry_run:
            created += 1
            self.stdout.write(f"WOULD CREATE Newsletter {title}")
            return created, skipped, failed

        newsletter = Newsletter.objects.create(
            title=title,
            pdf_file=pdf_path,
            thumbnail=thumbnail_path,
            issue_date=issue_date,
            is_published=fields.get("is_published", True),
        )
        existing.append(newsletter)
        created += 1
        self.stdout.write(f"CREATED Newsletter {title}")
        return created, skipped, failed

    def restore_founder(
        self,
        fields,
        existing,
        source_root,
        dry_run,
        created,
        skipped,
        failed,
    ):
        name = fields["name"]
        duplicate = any(
            item.name.casefold() == name.casefold() for item in existing
        )
        if duplicate:
            skipped += 1
            self.stdout.write(f"SKIP Site Founder {name}")
            return created, skipped, failed

        photo_path = self.upload_media(
            fields["photo"],
            source_root,
            dry_run,
        )
        if dry_run:
            created += 1
            self.stdout.write(f"WOULD CREATE Site Founder {name}")
            return created, skipped, failed

        founder = Founder.objects.create(
            name=name,
            photo=photo_path,
            order=fields.get("order", 0),
            is_active=fields.get("is_active", True),
        )
        existing.append(founder)
        created += 1
        self.stdout.write(f"CREATED Site Founder {name}")
        return created, skipped, failed

    def restore_spotlight(
        self,
        fields,
        existing,
        source_root,
        dry_run,
        created,
        skipped,
        failed,
    ):
        name = fields["name"]
        duplicate = any(
            item.name.casefold() == name.casefold() for item in existing
        )
        if duplicate:
            skipped += 1
            self.stdout.write(f"SKIP Spotlight {name}")
            return created, skipped, failed

        photo_path = self.upload_media(
            fields["photo"],
            source_root,
            dry_run,
        )
        if dry_run:
            created += 1
            self.stdout.write(f"WOULD CREATE Spotlight {name}")
            return created, skipped, failed

        spotlight = Spotlight.objects.create(
            name=name,
            achievement=fields["achievement"],
            photo=photo_path,
            order=fields.get("order", 0),
            is_published=fields.get("is_published", True),
        )
        existing.append(spotlight)
        created += 1
        self.stdout.write(f"CREATED Spotlight {name}")
        return created, skipped, failed
