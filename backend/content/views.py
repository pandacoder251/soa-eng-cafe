from django.db.models import Prefetch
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
    Spotlight,
    TeamCategory,
    TeamMember,
)
from .serializers import (
    CoreMemberSerializer,
    FounderSerializer,
    EventSerializer,
    NewsletterSerializer,
    SpotlightSerializer,
    TeamCategorySerializer,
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
        return FileResponse(
            newsletter.pdf_file.file,
            as_attachment=False,
            filename=Path(newsletter.pdf_file.name).name,
            content_type="application/pdf",
        )


class FounderViewSet(ReadOnlyModelViewSet):
    serializer_class = FounderSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Founder.objects.filter(is_active=True)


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


class SpotlightViewSet(ReadOnlyModelViewSet):
    serializer_class = SpotlightSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Spotlight.objects.filter(is_published=True)


class TeamView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        active_members = TeamMember.objects.filter(is_active=True).order_by(
            "display_order", "id"
        )
        categories = (
            TeamCategory.objects.filter(members__is_active=True)
            .distinct()
            .prefetch_related(Prefetch("members", queryset=active_members, to_attr="active_members"))
            .order_by("display_order", "id")
        )
        return Response(TeamCategorySerializer(categories, many=True).data)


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
