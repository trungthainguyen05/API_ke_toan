from django.conf import settings
from django.db import models

class AuditModel(models.Model):
    """Model trừu tượng: mọi bảng nghiệp vụ kế thừa để có dấu vết dữ liệu."""

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngày tạo")
    updated_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngày cập nhật")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+",
        verbose_name="Người tạo",
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+",
        verbose_name="Người cập nhật",
    )

    class meta:
        abstract = True