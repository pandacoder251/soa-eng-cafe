from django.http import FileResponse
from django.views.decorators.clickjacking import xframe_options_exempt
from pathlib import Path

from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ReadOnlyModelViewSet

from .models import CrewMember, Event, Founder, Newsletter
from .serializers import (
    CrewMemberSerializer,
    FounderSerializer,
    EventSerializer,
    NewsletterSerializer,
)


class NewsletterViewSet(ReadOnlyModelViewSet):
    serializer_class = NewsletterSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Newsletter.objects.filter(is_published=True)

    @action(detail=True, methods=["get"])
    @xframe_options_exempt
    def read(self, request, pk=None):
        newsletter = self.get_object()
        newsletter.pdf_file.open("rb")
        return FileResponse(
            newsletter.pdf_file.file,
            as_attachment=False,
            filename=Path(newsletter.pdf_file.name).name,
            content_type="application/pdf",
        )


class CrewMemberViewSet(ReadOnlyModelViewSet):
    serializer_class = CrewMemberSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return CrewMember.objects.filter(is_active=True)


class FounderViewSet(ReadOnlyModelViewSet):
    serializer_class = FounderSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Founder.objects.filter(is_active=True)


class EventViewSet(ReadOnlyModelViewSet):
    serializer_class = EventSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Event.objects.filter(is_published=True)
