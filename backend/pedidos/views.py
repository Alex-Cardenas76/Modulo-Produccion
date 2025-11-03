from rest_framework import viewsets
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Pedido
from .serializers import PedidoSerializer
from produccion.permissions import IsSameInmobiliaria

class PedidoViewSet(viewsets.ModelViewSet):
    serializer_class = PedidoSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['codigo', 'cliente__nombre', 'descripcion']
    permission_classes = [IsSameInmobiliaria]
    
    def get_queryset(self):
        """Filtrar pedidos según el tipo de usuario"""
        user = self.request.user
        
        # Superusuarios ven todos los pedidos
        if user.is_superuser:
            return Pedido.objects.all().select_related('cliente', 'id_inquilino')
        
        # Usuarios normales solo ven de su inquilino
        if hasattr(user, 'id_inquilino') and user.id_inquilino:
            return Pedido.objects.filter(
                id_inquilino=user.id_inquilino
            ).select_related('cliente')
        
        return Pedido.objects.none()
    
    def get_serializer_context(self):
        """Pasar contexto necesario al serializer"""
        context = super().get_serializer_context()
        context['request'] = self.request
        
        if hasattr(self.request.user, 'id_inquilino'):
            context['user_inquilino'] = self.request.user.id_inquilino
        
        return context
    
    def perform_create(self, serializer):
        """Asignar automáticamente la inmobiliaria al crear"""
        # El serializer ya maneja la asignación automática
        serializer.save()
    
    def perform_update(self, serializer):
        """Prevenir cambios de inmobiliaria en actualizaciones"""
        # El serializer ya maneja la prevención de cambios
        serializer.save()
