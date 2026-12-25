from django.core.management.base import BaseCommand

from content.models import Newsletter
from content.pdf_thumbnail import generate_newsletter_thumbnail


class Command(BaseCommand):
    help = "Generate missing first-page thumbnails for newsletter PDFs"

    def handle(self, *args, **options):
        generated = 0
        for newsletter in Newsletter.objects.filter(thumbnail=""):
            try:
                if generate_newsletter_thumbnail(newsletter):
                    generated += 1
            except Exception as exc:
                self.stderr.write(f"Could not generate {newsletter.pk}: {exc}")
        self.stdout.write(self.style.SUCCESS(f"Generated {generated} newsletter thumbnails."))
