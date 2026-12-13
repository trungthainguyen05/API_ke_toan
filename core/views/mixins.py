from django.db.models import ProtectedError
from rest_framework import status
from rest_framework.response import Response

class AuditViewSetMixin:
    """
    Dùng chung cho các ViewSet:
    - Tự gán created_by / updated_by khi người dùng đã đăng nhập.
    - Trả lỗi 409 (thay vì lỗi 500) khi xóa dữ liệu đang được tham chiếu.
    Phải đặt mixin này TRƯỚC ModelViewSet khi kế thừa.
    """
    def _current_user(self):
        user = self.request.user
        return user if user and user.is_authenticated else None

    def perform_create(self, serializer):
        user = self._current_user()
        serializer.save(created_by=user, updated_by=user)

    def perform_update(self, serializer):
        serializer.save(updated_by=self._current_user())

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {
                    "detail": "Không thể xóa vì dữ liệu đang được sử dụng. "
                    "Hãy chuyển sang ngừng sử dụng (is_active = false)."
                },
                status=status.HTTP_409_CONFLICT,
            )