from django.contrib import admin
from .models import Inmobiliaria, Cliente, Usuario

@admin.register(Inmobiliaria)
class InmobiliariaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'ruc', 'direccion', 'telefono')
    search_fields = ('nombre', 'ruc')

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'documento', 'tipo', 'telefono', 'email', 'id_inmobiliaria')
    list_filter = ('tipo', 'id_inmobiliaria')
    search_fields = ('nombre', 'documento', 'email')

@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('nombre_completo', 'email', 'rol', 'id_inmobiliaria')
    list_filter = ('rol', 'id_inmobiliaria')
    search_fields = ('nombre_completo', 'email')