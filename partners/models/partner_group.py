from django.db import models

from core.models import AuditModel

class PartnerGroup(AuditModel):
    code = models.CharField(max_length=20, unique=True, verbose_name="Mã nhóm đối tượng")
    name = models.CharField(max_length=255, verbose_name="Tên nhóm đối tượng")
    description = models.TextField(blank=True,default="", verbose_name="Mô tả")
    is_active = models.BooleanField(default=True, verbose_name="Đang sử dụng")

    class Meta:
        db_table = "partners_groups"
        ordering = ["code"]
        verbose_name = "Nhóm đối tượng"
        verbose_name_plural = "Nhóm đối tượng"

    def __str__(self):
        return f"{self.code} - {self.name}"
    