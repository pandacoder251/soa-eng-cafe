from io import BytesIO

import pymupdf
from django.core.files.base import ContentFile


def generate_newsletter_thumbnail(newsletter):
    if not newsletter.pdf_file:
        return None

    with newsletter.pdf_file.open("rb") as pdf_file:
        document = pymupdf.open(stream=pdf_file.read(), filetype="pdf")
        if document.page_count == 0:
            return None
        pixmap = document.load_page(0).get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5), alpha=False)
        document.close()

    png_data = pixmap.tobytes("png")
    filename = f"newsletter-{newsletter.pk}-first-page.png"
    newsletter.thumbnail.save(filename, ContentFile(png_data), save=False)
    type(newsletter).objects.filter(pk=newsletter.pk).update(thumbnail=newsletter.thumbnail.name)
    newsletter.thumbnail.name = newsletter.thumbnail.name
    return newsletter.thumbnail
