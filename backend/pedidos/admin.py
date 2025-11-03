from django.contrib import admin
from .models import Pedido

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'cliente', 'descripcion', 'fecha_creacion')
    list_filter = ('cliente', 'fecha_creacion')
    search_fields = ('codigo', 'cliente__nombre', 'descripcion')
    date_hierarchy = 'fecha_creacion'
