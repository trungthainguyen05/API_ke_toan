import re

from rest_framework import serializers

from partners.models import Partner

TAX_CODE_PATTERN = re.compile(r"^\d{10}(-\d{3})?$")
NATIONAL_ID_PATTERN = re.compile(r"^\d{12}$")
PHONE_PATTERN = re.compile(r"^[0-9+\-\s().]{8,20}$")


class PartnerSerializer(serializers.ModelSerializer):
    group_name = serializers.CharField(source="group.name", read_only=True)

    class Meta:
        model = Partner
        fields = [
            "id",
            "code",
            "name",
            "group",
            "group_name",
            "tax_code",
            "national_id",
            "address",
            "representative",
            "phone",
            "email",
            "bank_name",
            "bank_account",
            "note",
            "is_active",
            "created_at",
            "updated_at",
            "created_by",
            "updated_by",
        ]
        read_only_fields = ["id", "created_at", "updated_at", "created_by", "updated_by"]

    def to_internal_value(self, data):
        # MySQL không cho nhiều chuỗi rỗng "" trên cột unique, nên đổi "" thành NULL.
        data = data.copy()
        for field in ("tax_code", "national_id"):
            value = data.get(field)
            if isinstance(value, str) and not value.strip():
                data[field] = None
        return super().to_internal_value(data)

    def validate_code(self, value):
        cleaned = value.strip().upper()
        if not cleaned:
            raise serializers.ValidationError("Mã đối tượng không được để trống")
        return cleaned

    def validate_name(self, value):
        cleaned = value.strip()
        if not cleaned:
            raise serializers.ValidationError("Tên đối tượng không được để trống")
        return cleaned

    def validate_tax_code(self, value):
        if value is None:
            return value
        cleaned = value.strip()
        if not TAX_CODE_PATTERN.match(cleaned):
            raise serializers.ValidationError(
                "Mã số thuế phải gồm 10 chữ số hoặc 10 chữ số kèm '-xxx'"
            )
        return cleaned

    def validate_national_id(self, value):
        if value is None:
            return value
        cleaned = value.strip()
        if not NATIONAL_ID_PATTERN.match(cleaned):
            raise serializers.ValidationError("Số CCCD phải gồm đúng 12 chữ số")
        return cleaned

    def validate_phone(self, value):
        cleaned = value.strip()
        if cleaned and not PHONE_PATTERN.match(cleaned):
            raise serializers.ValidationError("Số điện thoại không hợp lệ")
        return cleaned

    def validate_group(self, value):
        if not value.is_active:
            raise serializers.ValidationError("Nhóm đối tượng này đã ngừng sử dụng")
        return value