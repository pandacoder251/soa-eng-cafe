from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    CoreMemberViewSet,
    EventViewSet,
    FounderViewSet,
    NewsletterViewSet,
    PodcastViewSet,
    SeasonalView,
    SiteContentView,
    SpotlightViewSet,
    TeamView,
)

router = DefaultRouter()
router.register("newsletters", NewsletterViewSet, basename="newsletter")
router.register("podcasts", PodcastViewSet, basename="podcast")
router.register("founders", FounderViewSet, basename="founder")
router.register("core-members", CoreMemberViewSet, basename="core-member")
router.register("events", EventViewSet, basename="event")
router.register("spotlights", SpotlightViewSet, basename="spotlight")

urlpatterns = [
    *router.urls,
    path("team/", TeamView.as_view(), name="team"),
    path("seasonal/", SeasonalView.as_view(), name="seasonal"),
    path("site-content/", SiteContentView.as_view(), name="site-content"),
]
