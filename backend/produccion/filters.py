import django_filters
from .models import OrdenProduccion

class OrdenProduccionFilter(django_filters.FilterSet):
    class Meta:
        model = OrdenProduccion
        fields = {
            'estado': ['exact'],
            'tipo': ['exact'],
            'prioridad': ['exact'],
            'cliente': ['exact'],
            'fecha_estimada': ['gte', 'lte'],
        }