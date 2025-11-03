from django.db import models
from base.models import Inmobiliaria, Cliente, Usuario

class OrdenProduccion(models.Model):
    TIPO_CHOICES = [
        ('Enmarcado', 'Enmarcado'),
        ('Minilab', 'Minilab'),
        ('Graduación', 'Graduación'),
        ('Corte Láser', 'Corte Láser'),
        ('Edición Digital', 'Edición Digital'),
        ('Otro', 'Otro'),
    ]
    
    ESTADO_CHOICES = [
        ('Pendiente', 'Pendiente'),
        ('En Proceso', 'En Proceso'),
        ('Terminado', 'Terminado'),
        ('Entregado', 'Entregado'),
    ]
    
    PRIORIDAD_CHOICES = [
        ('Baja', 'Baja'),
        ('Normal', 'Normal'),
        ('Media', 'Media'),
        ('Alta', 'Alta'),
    ]
    
    numero_op = models.CharField(max_length=20, unique=True)
    pedido = models.CharField(max_length=20)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='ordenes')
    descripcion = models.TextField()
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='Pendiente')
    prioridad = models.CharField(max_length=20, choices=PRIORIDAD_CHOICES, default='Normal')
    operario = models.ForeignKey(
        Usuario, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='ordenes_asignadas',
        limit_choices_to={'rol': 'Operario'}
    )
    fecha_estimada = models.DateField()
    id_inmobiliaria = models.ForeignKey(Inmobiliaria, on_delete=models.CASCADE, related_name='ordenes')
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.numero_op
    
    class Meta:
        verbose_name = "Orden de Producción"
        verbose_name_plural = "Órdenes de Producción"
        ordering = ['-creado_en']