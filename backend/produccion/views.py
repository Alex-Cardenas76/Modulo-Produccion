from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import OrdenProduccion
from .serializers import OrdenProduccionSerializer
from .filters import OrdenProduccionFilter
from .permissions import IsSameInmobiliaria

class OrdenProduccionViewSet(viewsets.ModelViewSet):
    serializer_class = OrdenProduccionSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = OrdenProduccionFilter
    search_fields = ['numero_op', 'cliente__nombre', 'pedido__codigo', 'descripcion']
    permission_classes = [IsSameInmobiliaria]
    
    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'id_inmobiliaria'):
            return OrdenProduccion.objects.filter(
                id_inmobiliaria=user.id_inmobiliaria
            ).select_related('pedido', 'cliente', 'operario')
        return OrdenProduccion.objects.none()
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        if hasattr(self.request.user, 'id_inmobiliaria'):
            context['user_inmobiliaria'] = self.request.user.id_inmobiliaria
        return context
    
    def perform_create(self, serializer):
        # Asignar automáticamente la inmobiliaria del usuario autenticado
        serializer.save(id_inmobiliaria=self.request.user.id_inmobiliaria)
    
    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        # Endpoint para obtener conteo de órdenes por estado
        user = self.request.user
        if hasattr(user, 'id_inmobiliaria'):
            queryset = OrdenProduccion.objects.filter(id_inmobiliaria=user.id_inmobiliaria)
            pendientes = queryset.filter(estado='Pendiente').count()
            en_proceso = queryset.filter(estado='En Proceso').count()
            terminados = queryset.filter(estado='Terminado').count()
            entregados = queryset.filter(estado='Entregado').count()
            total = queryset.count()
            
            return Response({
                'pendientes': pendientes,
                'en_proceso': en_proceso,
                'terminados': terminados,
                'entregados': entregados,
                'total': total
            })
        return Response({'error': 'Usuario no asociado a una inmobiliaria'}, status=status.HTTP_400_BAD_REQUEST)