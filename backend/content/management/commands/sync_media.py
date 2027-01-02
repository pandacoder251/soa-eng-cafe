import re
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage
from django.core.management.base import BaseCommand

from content.models import CoreMember, Founder, Newsletter, Spotlight


NEWSLETTER_THUMBNAILS = {
    1: "newsletters/thumbnails/newsletter-1-first-page.png",
    2: "newsletters/thumbnails/newsletter-2-first-page.png",
    3: "newsletters/thumbnails/newsletter-3-first-page.png",
    4: "newsletters/thumbnails/newsletter-4-first-page.png",
    5: "newsletters/thumbnails/newsletter-5-first-page.png",
    6: "newsletters/thumbnails/newsletter-6-first-page.png",
    8: "newsletters/thumbnails/newsletter-8-first-page.png",
    11: "newsletters/thumbnails/newsletter-11-first-page.png",
    12: "newsletters/thumbnails/newsletter-12-first-page.png",
    13: "newsletters/thumbnails/newsletter-13-first-page.png",
}


def normalize(value):
    return re.sub(r"[^a-z0-9]", "", value.lower())


def match_file(name, files):
    target = normalize(name)
    candidates = []
    for relative_path in files:
        stem = normalize(Path(relative_path).stem)
        if target and (target in stem or stem in target):
            candidates.append(relative_path)
    return candidates[0] if len(candidates) == 1 else None


def match_profile_file(name, current, files):
    if (
        current in files
        and not Path(current).stem.lower().startswith("blank_profile")
    ):
        return current
    return match_file(name, files)


class Command(BaseCommand):
    help = (
        "Upload repository media to configured storage and synchronize "
        "site founder, profile, spotlight, and newsletter database paths."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Report changes without copying files or updating database rows.",
        )

    def handle(self, *args, **options):
        dry_run = options["dry_run"]
        source_root = Path(settings.BASE_DIR) / "media"
        source_files = {
            str(path.relative_to(source_root)).replace("\\", "/")
            for path in source_root.rglob("*")
            if path.is_file()
        }

        copied = 0
        for relative_path in sorted(source_files):
            source = source_root / relative_path
            if default_storage.exists(relative_path):
                continue
            if dry_run:
                self.stdout.write(f"WOULD COPY {relative_path}")
            else:
                with source.open("rb") as source_file:
                    saved_name = default_storage.save(
                        relative_path,
                        File(source_file),
                    )
                self.stdout.write(f"COPIED {saved_name}")
            copied += 1

        profile_files = {
            path for path in source_files if path.startswith("profiles/")
        }
        spotlight_files = {
            path for path in source_files if path.startswith("spotlights/")
        }
        newsletter_files = {
            path for path in source_files if path.startswith("newsletters/")
            and not path.startswith("newsletters/thumbnails/")
        }
        thumbnail_files = {
            path for path in source_files
            if path.startswith("newsletters/thumbnails/")
        }

        updated = 0
        for member in CoreMember.objects.all():
            current = member.photo.name if member.photo else ""
            target = match_profile_file(
                member.name, current, profile_files
            )
            if target and current != target:
                if dry_run:
                    self.stdout.write(
                        f"WOULD UPDATE CoreMember {member.pk} photo -> {target}"
                    )
                else:
                    CoreMember.objects.filter(pk=member.pk).update(photo=target)
                    self.stdout.write(
                        f"UPDATED CoreMember {member.pk} photo -> {target}"
                    )
                updated += 1

        for founder in Founder.objects.all():
            current = founder.photo.name if founder.photo else ""
            target = match_profile_file(
                founder.name, current, profile_files
            )
            if target and current != target:
                if dry_run:
                    self.stdout.write(
                        f"WOULD UPDATE Site Founder {founder.pk} photo -> {target}"
                    )
                else:
                    Founder.objects.filter(pk=founder.pk).update(photo=target)
                    self.stdout.write(
                        f"UPDATED Site Founder {founder.pk} photo -> {target}"
                    )
                updated += 1

        for spotlight in Spotlight.objects.all():
            current = spotlight.photo.name if spotlight.photo else ""
            target = current if current in spotlight_files else match_file(
                spotlight.name, spotlight_files
            )
            if target and current != target:
                if dry_run:
                    self.stdout.write(
                        f"WOULD UPDATE Spotlight {spotlight.pk} photo -> {target}"
                    )
                else:
                    Spotlight.objects.filter(pk=spotlight.pk).update(photo=target)
                    self.stdout.write(
                        f"UPDATED Spotlight {spotlight.pk} photo -> {target}"
                    )
                updated += 1

        for newsletter in Newsletter.objects.all():
            current_pdf = (
                newsletter.pdf_file.name if newsletter.pdf_file else ""
            )
            target_pdf = (
                current_pdf
                if current_pdf in newsletter_files
                else match_file(newsletter.title, newsletter_files)
            )
            current_thumbnail = (
                newsletter.thumbnail.name if newsletter.thumbnail else ""
            )
            target_thumbnail = (
                current_thumbnail
                if current_thumbnail in thumbnail_files
                else NEWSLETTER_THUMBNAILS.get(newsletter.pk)
            )
            if target_thumbnail and target_thumbnail not in thumbnail_files:
                target_thumbnail = None

            changes = {}
            if target_pdf and current_pdf != target_pdf:
                changes["pdf_file"] = target_pdf
            if target_thumbnail and current_thumbnail != target_thumbnail:
                changes["thumbnail"] = target_thumbnail
            if changes:
                if dry_run:
                    self.stdout.write(
                        f"WOULD UPDATE Newsletter {newsletter.pk} {changes}"
                    )
                else:
                    Newsletter.objects.filter(pk=newsletter.pk).update(**changes)
                    self.stdout.write(
                        f"UPDATED Newsletter {newsletter.pk} {changes}"
                    )
                updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Media sync complete: copied={copied}, database_rows_updated={updated}"
            )
        )
