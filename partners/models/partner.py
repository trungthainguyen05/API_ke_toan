from django.db import models

from core.models import AuditModel
from partners.models.partner_group import PartnerGroup


class Partner(AuditModel):
    code = models.CharField(max_length=30, unique=True, verbose_name="Mã đối tượng")
    name = models.CharField(max_length=255, db_index=True, verbose_name="Tên đối tượng")
    group = models.ForeignKey(
        PartnerGroup,
        on_delete=models.PROTECT,
        related_name="partners",
        verbose_name="Nhóm đối tượng",
    )
    tax_code = models.CharField(
        max_length=14, unique=True, null=True, blank=True, verbose_name="Mã số thuế"
    )
    national_id = models.CharField(
        max_length=12, unique=True, null=True, blank=True, verbose_name="Số CCCD"
    )
    address = models.CharField(max_length=500, blank=True, default="", verbose_name="Địa chỉ")
    representative = models.CharField(
        max_length=255, blank=True, default="", verbose_name="Người đại diện"
    )
    phone = models.CharField(max_length=20, blank=True, default="", verbose_name="Số điện thoại")
    email = models.EmailField(blank=True, default="", verbose_name="Email")
    bank_name = models.CharField(max_length=255, blank=True, default="", verbose_name="Ngân hàng")
    bank_account = models.CharField(
        max_length=30, blank=True, default="", verbose_name="Số tài khoản"
    )
    note = models.TextField(blank=True, default="", verbose_name="Ghi chú")
    is_active = models.BooleanField(default=True, verbose_name="Đang sử dụng")

    class Meta:
        db_table = "partners_partners"
        ordering = ["code"]
        verbose_name = "Đối tượng"
        verbose_name_plural = "Đối tượng"

    def __str__(self):
        return f"{self.code} - {self.name}"