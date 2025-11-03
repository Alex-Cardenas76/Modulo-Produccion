from django.contrib import admin
from .models import OrdenProduccion

@admin.register(OrdenProduccion)
class OrdenProduccionAdmin(admin.ModelAdmin):
    list_display = ('numero_op', 'pedido', 'cliente', 'tipo', 'estado', 'prioridad', 
                   'operario', 'fecha_estimada', 'id_inmobiliaria')
    list_filter = ('estado', 'tipo', 'prioridad', 'id_inmobiliaria')
    search_fields = ('numero_op', 'pedido', 'descripcion', 'cliente__nombre')
    date_hierarchy = 'fecha_estimada'
    readonly_fields = ('creado_en', 'actualizado_en')