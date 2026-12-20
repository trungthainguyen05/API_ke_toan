from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand, CommandError

from core.permissions.roles import ALL_ROLES


class Command(BaseCommand):
    help = "Gán MỘT vai trò cho người dùng (thay thế vai trò cũ). VD: assign_role ketoan1 accountant"

    def add_arguments(self, parser):
        parser.add_argument("username")
        parser.add_argument("role", choices=ALL_ROLES)

    def handle(self, *args, **options):
        User = get_user_model()
        try:
            user = User.objects.get(username=options["username"])
        except User.DoesNotExist:
            raise CommandError(f"Không có người dùng '{options['username']}'")

        try:
            group = Group.objects.get(name=options["role"])
        except Group.DoesNotExist:
            raise CommandError("Chưa có nhóm vai trò. Chạy: python manage.py seed_roles")

        user.groups.remove(*Group.objects.filter(name__in=ALL_ROLES))
        user.groups.add(group)
        self.stdout.write(self.style.SUCCESS(f"{user.username} -> {group.name}"))