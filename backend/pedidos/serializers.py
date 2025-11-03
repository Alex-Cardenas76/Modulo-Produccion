from rest_framework import serializers
from .models import Pedido
from base.models import Cliente

class PedidoSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.CharField(source='cliente.nombre', read_only=True)
    
    class Meta:
        model = Pedido
        fields = ['id', 'codigo', 'cliente', 'cliente_nombre', 'descripcion', 'fecha_creacion', 'id_inquilino']
        read_only_fields = ['id', 'fecha_creacion', 'id_inquilino']  # id_inquilino siempre readonly
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        request = self.context.get('request')
        user_inquilino = self.context.get('user_inquilino')
        
        # Filtrar clientes por inquilino del usuario
        if user_inquilino:
            self.fields['cliente'].queryset = Cliente.objects.filter(id_inquilino=user_inquilino)
        
        # Ocultar id_inquilino para usuarios no superusuarios
        if request and hasattr(request, 'user'):
            if not request.user.is_superuser:
                # Remover id_inquilino de los campos visibles
                if 'id_inquilino' in self.fields:
                    del self.fields['id_inquilino']
    
    def create(self, validated_data):
        """Asignar automáticamente el inquilino del usuario autenticado"""
        request = self.context.get('request')
        
        # Asignar automáticamente el inquilino del usuario
        if request and hasattr(request.user, 'id_inquilino') and request.user.id_inquilino:
            validated_data['id_inquilino'] = request.user.id_inquilino
        
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        """Prevenir cambio de inquilino en actualizaciones"""
        # Remover id_inquilino de validated_data para prevenir cambios accidentales
        validated_data.pop('id_inquilino', None)
        return super().update(instance, validated_data)
    
    def to_representation(self, instance):
        """Personalizar la representación según el tipo de usuario"""
        data = super().to_representation(instance)
        request = self.context.get('request')
        
        # Solo mostrar id_inquilino a superusuarios
        if request and hasattr(request, 'user'):
            if not request.user.is_superuser and 'id_inquilino' in data:
                del data['id_inquilino']
        
        return data