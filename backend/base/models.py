from django.db import models

class Inmobiliaria(models.Model):
    nombre = models.CharField(max_length=100)
    ruc = models.CharField(max_length=20)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        verbose_name = "Inmobiliaria"
        verbose_name_plural = "Inmobiliarias"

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
    id_inmobiliaria = models.ForeignKey(Inmobiliaria, on_delete=models.CASCADE, related_name='clientes')
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

class Usuario(models.Model):
    ROL_CHOICES = [
        ('Administrador', 'Administrador'),
        ('Ventas', 'Ventas'),
        ('Producción', 'Producción'),
        ('Operario', 'Operario'),
    ]
    
    nombre_completo = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    rol = models.CharField(max_length=20, choices=ROL_CHOICES)
    id_inmobiliaria = models.ForeignKey(Inmobiliaria, on_delete=models.CASCADE, related_name='usuarios')
    
    def __str__(self):
        return f"{self.nombre_completo} - {self.rol}"
    
    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"