"""
URL configuration for config project.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from django.http import JsonResponse

from .health import health_check
from .media import serve_protected_media


# Backend homepage
def home(request):
    return JsonResponse({
        "status": "success",
        "message": "SOA English Cafe Backend is Running!",
        "api": "/api/",
        "admin": "/admin/"
    })


urlpatterns = [
    # Backend homepage
    path("", home, name="home"),
    path("healthz/", health_check, name="health"),

    # Django admin
    path("admin/", admin.site.urls),

    # API endpoints
    path("api/", include("content.urls")),
]


# Media file configuration
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
else:
    urlpatterns += [
        re_path(
            r"^media/(?P<path>.*)$",
            serve_protected_media,
        ),
    ]