from rest_framework import serializers
from .models import Pedido
from base.models import Cliente

class PedidoSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.CharField(source='cliente.nombre', read_only=True)
    
    class Meta:
        model = Pedido
        fields = ['id', 'codigo', 'cliente', 'cliente_nombre', 'descripcion', 'fecha_creacion', 'id_inmobiliaria']
        read_only_fields = ['id', 'fecha_creacion']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        user_inmobiliaria = self.context.get('user_inmobiliaria')
        if user_inmobiliaria:
            self.fields['cliente'].queryset = Cliente.objects.filter(id_inmobiliaria=user_inmobiliaria)