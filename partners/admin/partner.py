from django.contrib import admin
from partners.models import Partner

@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "group", "tax_code", "phone", "is_active")
    list_filter = ("group", "is_active")
    search_fields = ("code", "name", "tax_code", "national_id", "phone")
    list_select_related = ("group",)
    readonly_fields = ("created_at", "updated_at", "created_by", "updated_by")
    