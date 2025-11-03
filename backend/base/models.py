from django.db import models
from django.contrib.auth.models import AbstractUser

class Inquilino(models.Model):
    nombre = models.CharField(max_length=100)
    ruc = models.CharField(max_length=20)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        verbose_name = "Inquilino"
        verbose_name_plural = "Inquilinos"

class Cliente(models.Model):
    TIPO_CHOICES = [
        ('Particular', 'Particular'),
        ('Colegio', 'Colegio'),
        ('Empresa', 'Empresa'),
    ]
    
    nombre = models.CharField(max_length=100)
    documento = models.CharField(max_length=20)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()
    direccion = models.CharField(max_length=200)
    id_inquilino = models.ForeignKey(Inquilino, on_delete=models.CASCADE, related_name='clientes')
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

class CustomUser(AbstractUser):
    """
    Custom User model que extiende AbstractUser con campos específicos del negocio
    """
    ROL_CHOICES = [
        ('Administrador', 'Administrador'),
        ('Ventas', 'Ventas'),
        ('Producción', 'Producción'),
        ('Operario', 'Operario'),
    ]
    
    # Campos adicionales específicos del negocio
    nombre_completo = models.CharField(max_length=100, blank=True)
    rol = models.CharField(max_length=20, choices=ROL_CHOICES, default='Operario')
    id_inquilino = models.ForeignKey(
        Inquilino, 
        on_delete=models.CASCADE, 
        related_name='usuarios',
        null=True,
        blank=True
    )
    
    def save(self, *args, **kwargs):
        # Si no se proporciona nombre_completo, usar first_name + last_name
        if not self.nombre_completo and (self.first_name or self.last_name):
            self.nombre_completo = f"{self.first_name} {self.last_name}".strip()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.username} - {self.nombre_completo} ({self.rol})"
    
    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

