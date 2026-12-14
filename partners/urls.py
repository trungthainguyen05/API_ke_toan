from rest_framework.routers import SimpleRouter

from partners.views import PartnerGroupViewSet, PartnerViewSet

router = SimpleRouter()
router.register("partner-groups", PartnerGroupViewSet, basename="partner-group")
router.register("partners", PartnerViewSet, basename="partner")

urlpatterns = router.urls