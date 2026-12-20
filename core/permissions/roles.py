ADMIN = "admin"
CHIEF_ACCOUNTANT = "chief_accountant"
ACCOUNTANT = "accountant"
VIEWER = "viewer"

ALL_ROLES = (ADMIN, CHIEF_ACCOUNTANT, ACCOUNTANT, VIEWER)

ROLE_LABELS = {
    ADMIN: "Quản trị viên (Admin)",
    CHIEF_ACCOUNTANT: "Kế toán trưởng (Chief Accountant)",
    ACCOUNTANT: "Kế toán viên (Accountant)",
    VIEWER: "Chỉ xem (Viewer)",
}

# Mặc định cho thao tác đọc / ghi / xóa. ViewSet có thể ghi đè.
READ_ROLES = ALL_ROLES
WRITE_ROLES = (ADMIN, CHIEF_ACCOUNTANT, ACCOUNTANT)
DELETE_ROLES = (ADMIN, CHIEF_ACCOUNTANT)


def get_user_roles(user):
    """Trả về tập mã vai trò của user (cache trên đối tượng user, 1 query/request)."""
    if not hasattr(user, "_role_cache"):
        user._role_cache = set(
            user.groups.filter(name__in=ALL_ROLES).values_list("name", flat=True)
        )
    return user._role_cache