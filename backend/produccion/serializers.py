from rest_framework import serializers
from .models import OrdenProduccion
from base.models import Cliente, Usuario

class OrdenProduccionSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.ReadOnlyField(source='cliente.nombre')
    operario_nombre = serializers.ReadOnlyField(source='operario.nombre_completo')
    
    class Meta:
        model = OrdenProduccion
        fields = [
            'id', 'numero_op', 'pedido', 'cliente', 'cliente_nombre', 
            'descripcion', 'tipo', 'estado', 'prioridad', 'operario', 
            'operario_nombre', 'fecha_estimada', 'id_inmobiliaria',
            'creado_en', 'actualizado_en'
        ]
        read_only_fields = ['id', 'creado_en', 'actualizado_en']
    
    def validate_numero_op(self, value):
        # Verificar que el número de OP sea único
        if OrdenProduccion.objects.filter(numero_op=value).exists():
            if self.instance and self.instance.numero_op == value:
                return value
            raise serializers.ValidationError("Este número de orden ya existe.")
        return value
    
    def validate_operario(self, value):
        # Verificar que el operario tenga el rol correcto
        if value and value.rol != 'Operario':
            raise serializers.ValidationError("El usuario seleccionado no tiene el rol de Operario.")
        return value
    
    def validate(self, data):
        # Verificar que todos los campos requeridos estén presentes
        required_fields = ['numero_op', 'pedido', 'cliente', 'descripcion', 
                          'tipo', 'estado', 'prioridad', 'operario', 
                          'fecha_estimada', 'id_inmobiliaria']
        
        for field in required_fields:
            if field not in data and (not self.instance or not getattr(self.instance, field)):
                raise serializers.ValidationError({field: "Este campo es requerido."})
        
        return data