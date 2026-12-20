from rest_framework.permissions import SAFE_METHODS, BasePermission

from core.permissions import roles


class RolePermission(BasePermission):
    """
    Phân quyền theo vai trò dựa trên HTTP method:
      - GET/HEAD/OPTIONS -> read_roles
      - DELETE           -> delete_roles
      - POST/PUT/PATCH   -> write_roles
    ViewSet có thể ghi đè bằng thuộc tính read_roles / write_roles / delete_roles.
    """

    message = "Bạn không có quyền thực hiện thao tác này."

    def has_permission(self, request, view):
        user = request.user
        if not (user and user.is_authenticated):
            return False
        if user.is_superuser:
            return True

        if request.method in SAFE_METHODS:
            allowed = getattr(view, "read_roles", roles.READ_ROLES)
        elif request.method == "DELETE":
            allowed = getattr(view, "delete_roles", roles.DELETE_ROLES)
        else:
            allowed = getattr(view, "write_roles", roles.WRITE_ROLES)

        return bool(roles.get_user_roles(user) & set(allowed))