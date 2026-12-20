from django.contrib.auth import get_user_model
from rest_framework import serializers
from core.permissions import roles

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    roles = serializers.SerializerMethodField()
    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name", "is_staff", "roles"]
        read_only_fields = ["id", "username", "email", "first_name", "last_name", "is_staff"]
        
    def get_roles(self, obj):
        if obj.is_superuser:
            return [roles.ADMIN]
        return sorted(roles.get_user_roles(obj))

class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()