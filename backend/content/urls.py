from rest_framework.routers import DefaultRouter

from .views import (
    CoreMemberViewSet,
    EventViewSet,
    FounderViewSet,
    NewsletterViewSet,
)

router = DefaultRouter()
router.register("newsletters", NewsletterViewSet, basename="newsletter")
router.register("founders", FounderViewSet, basename="founder")
router.register("core-members", CoreMemberViewSet, basename="core-member")
router.register("events", EventViewSet, basename="event")

urlpatterns = router.urls
