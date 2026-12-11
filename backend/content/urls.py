from rest_framework.routers import DefaultRouter

from .views import CrewMemberViewSet, FounderViewSet, NewsletterViewSet

router = DefaultRouter()
router.register("newsletters", NewsletterViewSet, basename="newsletter")
router.register("crew", CrewMemberViewSet, basename="crew")
router.register("founders", FounderViewSet, basename="founder")

urlpatterns = router.urls
