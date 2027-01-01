import logging

from django.conf import settings
from django.db import DatabaseError, connection
from django.http import JsonResponse
from django.views.decorators.http import require_GET

logger = logging.getLogger(__name__)


@require_GET
def health_check(_request):
    storage_status = (
        "configured" if settings.USE_SUPABASE_STORAGE else "local"
    )

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except DatabaseError as error:
        logger.warning(
            "Health check database probe failed (%s).",
            error.__class__.__name__,
        )
        return JsonResponse(
            {
                "status": "unhealthy",
                "checks": {
                    "database": "unavailable",
                    "storage": storage_status,
                },
            },
            status=503,
        )

    return JsonResponse(
        {
            "status": "ok",
            "checks": {
                "database": "ok",
                "storage": storage_status,
            },
        }
    )
