from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand

from core.permissions.roles import ALL_ROLES, ROLE_LABELS


class Command(BaseCommand):
    help = "Tạo các nhóm vai trò mặc định (chạy lại nhiều lần vẫn an toàn)."

    def handle(self, *args, **options):
        for role in ALL_ROLES:
            _, created = Group.objects.get_or_create(name=role)
            status = "đã tạo" if created else "đã có"
            self.stdout.write(f"{role} ({ROLE_LABELS[role]}): {status}")
        self.stdout.write(self.style.SUCCESS("Hoàn tất."))