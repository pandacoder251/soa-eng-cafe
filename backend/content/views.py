import re
from pathlib import Path

from django.db.models.functions import Lower
from django.http import FileResponse, HttpResponse, StreamingHttpResponse
from django.utils.http import content_disposition_header
from django.views.decorators.clickjacking import xframe_options_exempt

from config.media import get_local_media_path
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ReadOnlyModelViewSet

from .models import (
    CoreMember,
    Event,
    Founder,
    Newsletter,
    Podcast,
    Spotlight,
)
from .serializers import (
    CoreMemberSerializer,
    FounderSerializer,
    EventSerializer,
    NewsletterSerializer,
    PodcastSerializer,
    SpotlightSerializer,
)
from .season import get_current_season


def _parse_byte_range(range_header, file_size):
    match = re.fullmatch(r"bytes=(\d*)-(\d*)", range_header or "")
    if not match:
        return None

    start_text, end_text = match.groups()
    if not start_text:
        suffix_length = int(end_text or "0")
        if suffix_length == 0 or file_size == 0:
            raise ValueError("Unsatisfiable byte range")
        return max(file_size - suffix_length, 0), file_size - 1

    start = int(start_text)
    end = int(end_text) if end_text else file_size - 1
    if file_size == 0 or start >= file_size or end < start:
        raise ValueError("Unsatisfiable byte range")

    return start, min(end, file_size - 1)


def _stream_byte_range(file_obj, length, chunk_size=64 * 1024):
    remaining = length
    try:
        while remaining:
            chunk = file_obj.read(min(chunk_size, remaining))
            if not chunk:
                break
            remaining -= len(chunk)
            yield chunk
    finally:
        file_obj.close()


def _open_newsletter_pdf(newsletter, local_path):
    if local_path is not None:
        return local_path.open("rb")
    newsletter.pdf_file.open("rb")
    return newsletter.pdf_file.file


class NewsletterViewSet(ReadOnlyModelViewSet):
    serializer_class = NewsletterSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Newsletter.objects.filter(is_published=True)

    @action(detail=True, methods=["get"])
    @xframe_options_exempt
    def read(self, request, pk=None):
        newsletter = self.get_object()
        local_pdf = get_local_media_path(newsletter.pdf_file.name)
        file_size = (
            local_pdf.stat().st_size
            if local_pdf is not None
            else newsletter.pdf_file.size
        )
        range_header = request.headers.get("Range")

        try:
            byte_range = _parse_byte_range(range_header, file_size)
        except ValueError:
            response = HttpResponse(status=416)
            response["Content-Range"] = f"bytes */{file_size}"
            response["Accept-Ranges"] = "bytes"
            response["Cache-Control"] = "no-store, private"
            response["X-Content-Type-Options"] = "nosniff"
            return response

        filename = Path(newsletter.pdf_file.name).name
        if byte_range:
            start, end = byte_range
            file_obj = _open_newsletter_pdf(newsletter, local_pdf)
            file_obj.seek(start)
            response = StreamingHttpResponse(
                _stream_byte_range(file_obj, end - start + 1),
                status=206,
                content_type="application/pdf",
            )
            response["Content-Range"] = (
                f"bytes {start}-{end}/{file_size}"
            )
            response["Content-Length"] = str(end - start + 1)
            response["Content-Disposition"] = content_disposition_header(
                False,
                filename,
            )
        else:
            response = FileResponse(
                _open_newsletter_pdf(newsletter, local_pdf),
                as_attachment=False,
                filename=filename,
                content_type="application/pdf",
            )

        response["Accept-Ranges"] = "bytes"
        response["Cache-Control"] = "no-store, private"
        response["X-Content-Type-Options"] = "nosniff"
        return response


class FounderViewSet(ReadOnlyModelViewSet):
    serializer_class = FounderSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Founder.objects.filter(is_active=True).order_by("order", "id")


class CoreMemberViewSet(ReadOnlyModelViewSet):
    serializer_class = CoreMemberSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = CoreMember.objects.filter(is_active=True)
        category = self.request.query_params.get("category")
        if category:
            queryset = queryset.filter(category=category)
        return queryset


class EventViewSet(ReadOnlyModelViewSet):
    serializer_class = EventSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Event.objects.filter(is_published=True)


class PodcastViewSet(ReadOnlyModelViewSet):
    serializer_class = PodcastSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Podcast.objects.filter(is_active=True).order_by("order", "id")


class SpotlightViewSet(ReadOnlyModelViewSet):
    serializer_class = SpotlightSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Spotlight.objects.filter(is_published=True)


class TeamView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        categories = [
            ("secretariat", "Secretariat", 0),
            ("tech", "Tech Team", 1),
            ("content team", "Core Member", 2),
        ]
        data = []
        for category, label, display_order in categories:
            members = CoreMember.objects.filter(
                is_active=True,
                category=category,
            )
            if category == "content team":
                members = members.order_by(Lower("name"))
            else:
                members = members.order_by("order", "name")
            data.append({
                "id": category,
                "name": label,
                "display_order": display_order,
                "members": CoreMemberSerializer(
                    members,
                    many=True,
                    context={"request": request},
                ).data,
            })
        return Response(data)


class SeasonalView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({"season": get_current_season()})


class SiteContentView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        context = {"request": request}
        return Response(
            {
                "seasonal": {"season": get_current_season()},
                "newsletters": NewsletterSerializer(
                    Newsletter.objects.filter(is_published=True),
                    many=True,
                    context=context,
                ).data,
                "founders": FounderSerializer(
                    Founder.objects.filter(is_active=True),
                    many=True,
                    context=context,
                ).data,
                "core_members": CoreMemberSerializer(
                    CoreMember.objects.filter(is_active=True),
                    many=True,
                    context=context,
                ).data,
                "events": EventSerializer(
                    Event.objects.filter(is_published=True),
                    many=True,
                    context=context,
                ).data,
                "spotlights": SpotlightSerializer(
                    Spotlight.objects.filter(is_published=True),
                    many=True,
                    context=context,
                ).data,
            }
        )
