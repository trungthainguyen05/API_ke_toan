from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenBlacklistView,
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("admin/", admin.site.urls),
     # Xác thực JWT
    path("api/v1/", include("accounts.urls")),
    
    # Nghiệp vụ
    path("api/accounting/",include("accounting.urls")),
    path("api/v1/", include("partners.urls")),
]
