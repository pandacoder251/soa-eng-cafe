from pathlib import Path

from django.conf import settings
from django.http import Http404
from django.views.static import serve


def serve_protected_media(request, path):
    if Path(path).suffix.lower() == ".pdf":
        raise Http404("PDF files are available through the newsletter reader.")
    return serve(request, path, document_root=settings.MEDIA_ROOT)
