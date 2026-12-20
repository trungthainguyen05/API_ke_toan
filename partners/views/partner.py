from rest_framework import filters, viewsets

from core.views import AuditViewSetMixin
from partners.models import Partner
from partners.serializers import PartnerSerializer
from core.permissions import RolePermission


class PartnerViewSet(AuditViewSetMixin, viewsets.ModelViewSet):
    permission_classes = [RolePermission]
    serializer_class = PartnerSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["code", "name", "tax_code", "national_id", "phone"]
    ordering_fields = ["code", "name", "created_at"]

    def get_queryset(self):
        # select_related("group") để tránh N+1 query khi hiển thị group_name
        queryset = Partner.objects.select_related("group")

        group = self.request.query_params.get("group")
        if group:
            queryset = queryset.filter(group_id=group)

        is_active = self.request.query_params.get("is_active")
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == "true")

        return queryset