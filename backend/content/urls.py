from rest_framework.routers import DefaultRouter

from .views import (
    CrewMemberViewSet,
    EventViewSet,
    FounderViewSet,
    NewsletterViewSet,
)

router = DefaultRouter()
router.register("newsletters", NewsletterViewSet, basename="newsletter")
router.register("crew", CrewMemberViewSet, basename="crew")
router.register("founders", FounderViewSet, basename="founder")
router.register("events", EventViewSet, basename="event")

urlpatterns = router.urls
