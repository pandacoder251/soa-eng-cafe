from django.db.models.functions import Lower
from django.http import FileResponse
from django.views.decorators.clickjacking import xframe_options_exempt
from pathlib import Path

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
        response = FileResponse(
            newsletter.pdf_file.file,
            as_attachment=False,
            filename=Path(newsletter.pdf_file.name).name,
            content_type="application/pdf",
        )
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
