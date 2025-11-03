from rest_framework import serializers
from .models import OrdenProduccion
from base.models import Cliente, Usuario
from pedidos.models import Pedido

class OrdenProduccionSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.ReadOnlyField(source='cliente.nombre')
    operario_nombre = serializers.ReadOnlyField(source='operario.nombre_completo')
    pedido_codigo = serializers.ReadOnlyField(source='pedido.codigo')
    
    class Meta:
        model = OrdenProduccion
        fields = [
            'id', 'numero_op', 'pedido', 'pedido_codigo', 'cliente', 'cliente_nombre', 
            'descripcion', 'tipo', 'estado', 'prioridad', 'operario', 
            'operario_nombre', 'fecha_estimada', 'id_inmobiliaria',
            'creado_en', 'actualizado_en'
        ]
        read_only_fields = ['id', 'creado_en', 'actualizado_en']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        user_inmobiliaria = self.context.get('user_inmobiliaria')
        if user_inmobiliaria:
            # Solo pedidos del mismo inquilino
            self.fields['pedido'].queryset = Pedido.objects.filter(id_inmobiliaria=user_inmobiliaria)
            # Solo operarios del mismo inquilino
            self.fields['operario'].queryset = Usuario.objects.filter(
                rol='Operario',
                id_inmobiliaria=user_inmobiliaria
            )
    
    def validate(self, data):
        required_fields = ['numero_op', 'pedido', 'tipo', 'estado', 'prioridad', 'operario', 'fecha_estimada']
        for field in required_fields:
            if not data.get(field):
                raise serializers.ValidationError({field: "Este campo es obligatorio."})
        return data
    
    def create(self, validated_data):
        pedido = validated_data.get('pedido')
        request = self.context.get('request')
        if pedido:
            validated_data['cliente'] = pedido.cliente
        if request and hasattr(request, 'user'):
            validated_data['id_inmobiliaria'] = request.user.id_inmobiliaria
        return super().create(validated_data)
    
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