from rest_framework import permissions

class IsSameInmobiliaria(permissions.BasePermission):
    """
    Permiso que verifica que el usuario pertenezca a la misma inmobiliaria que el objeto
    """
    def has_object_permission(self, request, view, obj):
        # Verificar que el usuario pertenezca a la misma inmobiliaria que el objeto
        return obj.id_inmobiliaria == request.user.id_inmobiliaria