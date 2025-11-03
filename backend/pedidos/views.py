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
        user = self.request.user
        if hasattr(user, 'id_inmobiliaria'):
            return Pedido.objects.filter(
                id_inmobiliaria=user.id_inmobiliaria
            ).select_related('cliente')
        return Pedido.objects.none()
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        if hasattr(self.request.user, 'id_inmobiliaria'):
            context['user_inmobiliaria'] = self.request.user.id_inmobiliaria
        return context
