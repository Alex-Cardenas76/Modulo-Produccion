from django.contrib import admin
from .models import OrdenProduccion
from base.models import Usuario, Cliente
from pedidos.models import Pedido

@admin.register(OrdenProduccion)
class OrdenProduccionAdmin(admin.ModelAdmin):
    list_display = ('numero_op', 'pedido', 'cliente', 'tipo', 'estado', 'prioridad', 
                   'operario', 'fecha_estimada', 'id_inmobiliaria')
    list_filter = ('estado', 'tipo', 'prioridad', 'id_inmobiliaria')
    search_fields = ('numero_op', 'pedido__codigo', 'descripcion', 'cliente__nombre')
    date_hierarchy = 'fecha_estimada'
    readonly_fields = ('creado_en', 'actualizado_en')
    
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        """Filtrar campos relacionados según la inmobiliaria del usuario"""
        
        # Si el usuario tiene inmobiliaria asignada, filtrar por ella
        if hasattr(request.user, 'id_inmobiliaria') and request.user.id_inmobiliaria:
            user_inmobiliaria = request.user.id_inmobiliaria
            
            # Filtrar pedidos por inmobiliaria
            if db_field.name == "pedido":
                kwargs["queryset"] = Pedido.objects.filter(id_inmobiliaria=user_inmobiliaria)
            
            # Filtrar clientes por inmobiliaria
            elif db_field.name == "cliente":
                kwargs["queryset"] = Cliente.objects.filter(id_inmobiliaria=user_inmobiliaria)
            
            # Filtrar operarios por rol y inmobiliaria
            elif db_field.name == "operario":
                kwargs["queryset"] = Usuario.objects.filter(
                    rol='Operario',
                    id_inmobiliaria=user_inmobiliaria
                )
            
            # Filtrar inmobiliaria (solo mostrar la del usuario)
            elif db_field.name == "id_inmobiliaria":
                kwargs["queryset"] = kwargs["queryset"].filter(id=user_inmobiliaria.id)
        
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
    
    def get_queryset(self, request):
        """Filtrar órdenes por inmobiliaria del usuario"""
        qs = super().get_queryset(request)
        
        # Si el usuario tiene inmobiliaria, filtrar por ella
        if hasattr(request.user, 'id_inmobiliaria') and request.user.id_inmobiliaria:
            return qs.filter(id_inmobiliaria=request.user.id_inmobiliaria)
        
        return qs
    
    def save_model(self, request, obj, form, change):
        """Asignar automáticamente la inmobiliaria del usuario"""
        if hasattr(request.user, 'id_inmobiliaria') and request.user.id_inmobiliaria:
            obj.id_inmobiliaria = request.user.id_inmobiliaria
        super().save_model(request, obj, form, change)