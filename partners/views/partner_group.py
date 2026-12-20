from rest_framework import filters, viewsets

from core.views import AuditViewSetMixin
from partners.models import PartnerGroup
from partners.serializers import PartnerGroupSerializer
from core.permissions import RolePermission


class PartnerGroupViewSet(AuditViewSetMixin, viewsets.ModelViewSet):
    permission_classes = [RolePermission]
    serializer_class = PartnerGroupSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["code", "name"]
    ordering_fields = ["code", "name", "created_at"]

    def get_queryset(self):
        queryset = PartnerGroup.objects.all()

        is_active = self.request.query_params.get("is_active")
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == "true")

        return queryset