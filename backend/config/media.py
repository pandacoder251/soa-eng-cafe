from pathlib import Path

from django.conf import settings
from django.core.exceptions import SuspiciousFileOperation
from django.http import Http404
from django.utils._os import safe_join
from django.views.static import serve


def get_local_media_path(path):
    try:
        local_path = Path(safe_join(settings.MEDIA_ROOT, path))
    except SuspiciousFileOperation:
        return None
    return local_path if local_path.is_file() else None


def serve_protected_media(request, path):
    if Path(path).suffix.lower() == ".pdf":
        raise Http404("PDF files are available through the newsletter reader.")
    return serve(request, path, document_root=settings.MEDIA_ROOT)
