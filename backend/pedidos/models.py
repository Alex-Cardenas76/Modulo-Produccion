from django.db import models
from base.models import Cliente, Inmobiliaria

class Pedido(models.Model):
    codigo = models.CharField(max_length=20, unique=True)  # Ej: PED-001
    cliente = models.ForeignKey('base.Cliente', on_delete=models.PROTECT)
    descripcion = models.TextField(null=True, blank=True)
    fecha_creacion = models.DateField(auto_now_add=True)
    id_inmobiliaria = models.ForeignKey('base.Inmobiliaria', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.codigo} - {self.cliente.nombre}"
    
    class Meta:
        verbose_name = "Pedido"
        verbose_name_plural = "Pedidos"
        ordering = ['-fecha_creacion']
