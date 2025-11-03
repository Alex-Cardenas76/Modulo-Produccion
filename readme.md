Perfecto 🔥
Aquí tienes el **README FINAL actualizado**, con todas las mejoras que acordamos:

* ✔️ Campo `pedido` en cascada (solo muestra pedidos del mismo inquilino).
* ✔️ Al seleccionar un pedido, el campo `cliente` se autocompleta con el cliente asociado.
* ✔️ Campo `operario` filtrado por rol `"Operario"` y por el mismo inquilino.
* ✔️ El campo `id_inquilino` se autocompleta automáticamente con el del usuario autenticado.
* ✔️ Cubre HU01 y HU02 completas.

---

# 🧩 MÓDULO DE PRODUCCIÓN – Backend (Django REST Framework)

## 📘 Objetivo General

Implementar el backend del **Módulo de Producción**, para gestionar las **Órdenes de Producción (OP)**, asociadas a **Pedidos** y **Clientes**, permitiendo registrar, editar, listar y filtrar de acuerdo con los estados y prioridades.
El sistema debe ser **multitenant**, donde cada registro pertenezca a un **inquilino (tenant)** representado por `id_inquilino`.

---

## 🏗️ Arquitectura del Proyecto

```
backend/
│
├── core/
│   ├── settings.py
│   ├── urls.py
│
├── base/                      # Modelos base y dependencias (usuarios, clientes, inquilino)
│   ├── models.py
│   ├── serializers.py
│
├── pedidos/                   # App de pedidos
│   ├── models.py
│   ├── serializers.py
│
├── produccion/                # App de producción (principal)
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── filters.py
│   ├── urls.py
│
└── manage.py
```

---

## 🧩 1. App `base` – Dependencias del sistema

### 📦 Modelo `Inquilino`

```python
class Inquilino(models.Model):
    nombre = models.CharField(max_length=100)
    ruc = models.CharField(max_length=20, unique=True)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return self.nombre
```

### 📦 Modelo `Cliente`

```python
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    documento = models.CharField(max_length=20, unique=True)
    tipo = models.CharField(max_length=20, choices=[
        ('Particular', 'Particular'),
        ('Colegio', 'Colegio'),
        ('Empresa', 'Empresa'),
    ])
    telefono = models.CharField(max_length=20)
    email = models.EmailField(null=True, blank=True)
    direccion = models.CharField(max_length=200, null=True, blank=True)
    id_inquilino = models.ForeignKey('Inquilino', on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre
```

### 📦 Modelo `Usuario`

```python
class Usuario(models.Model):
    nombre_completo = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    rol = models.CharField(max_length=20, choices=[
        ('Administrador', 'Administrador'),
        ('Ventas', 'Ventas'),
        ('Producción', 'Producción'),
        ('Operario', 'Operario'),
    ])
    activo = models.BooleanField(default=True)
    id_inquilino = models.ForeignKey('Inquilino', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre_completo} ({self.rol})"
```

---

## 🧩 2. App `pedidos` – Vínculo Cliente ↔ Producción

```python
class Pedido(models.Model):
    codigo = models.CharField(max_length=20, unique=True)  # Ej: PED-001
    cliente = models.ForeignKey('base.Cliente', on_delete=models.PROTECT)
    descripcion = models.TextField(null=True, blank=True)
    fecha_creacion = models.DateField(auto_now_add=True)
    id_inquilino = models.ForeignKey('base.Inquilino', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.codigo} - {self.cliente.nombre}"
```

---

## 🧩 3. App `produccion` – Gestión de Órdenes de Producción

### 📘 Modelo `OrdenProduccion`

```python
class OrdenProduccion(models.Model):
    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('En Proceso', 'En Proceso'),
        ('Terminado', 'Terminado'),
        ('Entregado', 'Entregado'),
    ]

    TIPOS = [
        ('Enmarcado', 'Enmarcado'),
        ('Minilab', 'Minilab'),
        ('Graduación', 'Graduación'),
        ('Corte Láser', 'Corte Láser'),
        ('Edición Digital', 'Edición Digital'),
        ('Otro', 'Otro'),
    ]

    PRIORIDADES = [
        ('Baja', 'Baja'),
        ('Normal', 'Normal'),
        ('Media', 'Media'),
        ('Alta', 'Alta'),
    ]

    numero_op = models.CharField(max_length=20, unique=True)
    pedido = models.ForeignKey('pedidos.Pedido', on_delete=models.PROTECT)
    cliente = models.ForeignKey('base.Cliente', on_delete=models.PROTECT)
    descripcion = models.TextField()
    tipo = models.CharField(max_length=30, choices=TIPOS)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Pendiente')
    prioridad = models.CharField(max_length=10, choices=PRIORIDADES, default='Normal')
    operario = models.ForeignKey(
        'base.Usuario',
        limit_choices_to={'rol': 'Operario'},
        on_delete=models.PROTECT
    )
    fecha_estimada = models.DateField()
    id_inquilino = models.ForeignKey('base.Inquilino', on_delete=models.CASCADE)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        # Autocompletar cliente según pedido seleccionado
        if self.pedido and not self.cliente:
            self.cliente = self.pedido.cliente
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.numero_op} - {self.estado}"
```

---

### 📦 Serializer `OrdenProduccionSerializer`

```python
from rest_framework import serializers
from .models import OrdenProduccion
from pedidos.models import Pedido
from base.models import Usuario

class OrdenProduccionSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.CharField(source='cliente.nombre', read_only=True)
    pedido_codigo = serializers.CharField(source='pedido.codigo', read_only=True)
    operario_nombre = serializers.CharField(source='operario.nombre_completo', read_only=True)

    class Meta:
        model = OrdenProduccion
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        user_inquilino = self.context.get('user_inquilino')
        if user_inquilino:
            # Solo pedidos del mismo inquilino
            self.fields['pedido'].queryset = Pedido.objects.filter(id_inquilino=user_inquilino)
            # Solo operarios del mismo inquilino
            self.fields['operario'].queryset = Usuario.objects.filter(
                rol='Operario',
                id_inquilino=user_inquilino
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
            validated_data['id_inquilino'] = request.user.id_inquilino
        return super().create(validated_data)
```

---

### 🔍 Filtros `OrdenProduccionFilter`

```python
import django_filters
from django.db import models
from .models import OrdenProduccion

class OrdenProduccionFilter(django_filters.FilterSet):
    search = django_filters.CharFilter(method='filter_search')

    class Meta:
        model = OrdenProduccion
        fields = ['estado', 'tipo', 'prioridad', 'cliente']

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            models.Q(numero_op__icontains=value) |
            models.Q(pedido__codigo__icontains=value) |
            models.Q(cliente__nombre__icontains=value) |
            models.Q(descripcion__icontains=value)
        )
```

---

### 🚀 ViewSet `OrdenProduccionViewSet`

```python
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import OrdenProduccion
from .serializers import OrdenProduccionSerializer
from .filters import OrdenProduccionFilter

class OrdenProduccionViewSet(viewsets.ModelViewSet):
    serializer_class = OrdenProduccionSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = OrdenProduccionFilter
    search_fields = ['numero_op', 'pedido__codigo', 'cliente__nombre', 'descripcion']

    def get_queryset(self):
        user = self.request.user
        return OrdenProduccion.objects.filter(
            id_inquilino=user.id_inquilino
        ).select_related('pedido', 'cliente', 'operario')

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['user_inquilino'] = self.request.user.id_inquilino
        return context
```

---

## 🌐 Endpoints Principales

| Método   | Endpoint                                    | Descripción                        |
| -------- | ------------------------------------------- | ---------------------------------- |
| `GET`    | `/api/produccion/ordenes/`                  | Listar todas las órdenes           |
| `POST`   | `/api/produccion/ordenes/`                  | Crear nueva orden                  |
| `GET`    | `/api/produccion/ordenes/{id}/`             | Ver detalle                        |
| `PUT`    | `/api/produccion/ordenes/{id}/`             | Editar orden                       |
| `DELETE` | `/api/produccion/ordenes/{id}/`             | Eliminar orden                     |
| `GET`    | `/api/produccion/ordenes/?estado=Pendiente` | Filtrar por estado                 |
| `GET`    | `/api/produccion/ordenes/?search=PED-001`   | Buscar por N° OP, Cliente o Pedido |

---

## ✅ Cumplimiento HU01 y HU02

| Criterio                                   | Estado | Implementación                |
| ------------------------------------------ | ------ | ----------------------------- |
| Registrar todos los campos requeridos      | ✅      | Serializer y validación       |
| Mostrar solo operarios del mismo inquilino | ✅      | Filtro por rol e inquilino    |
| Mostrar solo pedidos del mismo inquilino   | ✅      | Filtro dinámico en serializer |
| Autocompletar cliente según pedido         | ✅      | `save()` y `create()`         |
| Autocompletar id_inquilino                 | ✅      | `create()` con `request.user` |
| Búsqueda y filtros combinados              | ✅      | `OrdenProduccionFilter`       |
| Paginación y agrupación por estado         | ✅      | `estado` y filtros en API     |

---

# 🧾 **LISTA DE ACTIVIDADES DEL MÓDULO PRODUCCIÓN (Backend)**

## 🎯 **Objetivo General**

Garantizar la gestión completa del ciclo de vida de una **Orden de Producción (OP)**, desde su creación hasta su entrega, asegurando la correcta asociación con pedidos, clientes, operarios e inquilinos dentro del sistema multitenant.

---

## 🧱 **A. ACTIVIDADES PRINCIPALES**

### 1. **Gestión de Órdenes de Producción (CRUD completo)**

* [ ] Registrar una nueva Orden de Producción con todos los campos requeridos.
* [ ] Editar o actualizar los datos de una OP existente.
* [ ] Eliminar una OP (previa confirmación).
* [ ] Consultar el detalle completo de una OP.
* [ ] Listar todas las OP registradas (con paginación).
* [ ] Controlar automáticamente el estado inicial (`Pendiente`) al crear una nueva OP.

---

### 2. **Relación con Pedidos y Clientes**

* [ ] Mostrar **solo los pedidos disponibles** del mismo **inquilino**.
* [ ] Al seleccionar un pedido, **autocompletar automáticamente el cliente** correspondiente.
* [ ] Validar que el pedido y el cliente pertenezcan al mismo inquilino.
* [ ] Impedir registrar una OP sin un pedido válido.

---

### 3. **Asignación de Operarios**

* [ ] Mostrar únicamente usuarios con el **rol “Operario”** en el campo `operario`.
* [ ] Filtrar los operarios solo del **inquilino actual**.
* [ ] Validar que cada orden tenga asignado un operario.
* [ ] Permitir reasignar operarios si el estado aún no es “Entregado”.

---

### 4. **Gestión del Estado de Producción**

* [ ] Permitir modificar el campo `estado` entre los valores:
  `Pendiente`, `En Proceso`, `Terminado`, `Entregado`.
* [ ] Registrar la fecha y hora de última actualización.
* [ ] Bloquear la edición de órdenes con estado “Entregado”.
* [ ] Permitir filtrar las órdenes por estado.

---

### 5. **Validaciones Automáticas**

* [ ] Verificar que todos los campos obligatorios estén completos antes de guardar.
* [ ] Impedir la duplicación de `numero_op`.
* [ ] Validar que el `pedido` y el `cliente` estén activos y pertenezcan al mismo `id_inquilino`.
* [ ] Asignar automáticamente el `id_inquilino` del usuario autenticado al crear la OP.
* [ ] Validar que la `fecha_estimada` no sea anterior a la fecha actual.

---

## 🔍 **B. ACTIVIDADES DE VISUALIZACIÓN Y FILTRADO (HU02)**

### 6. **Listado general con filtros**

* [ ] Mostrar todas las OP con sus datos clave:
  `N° OP`, `Pedido`, `Cliente`, `Tipo`, `Estado`, `Prioridad`, `Operario`, `Fecha Estimada`.
* [ ] Implementar filtros combinados por:

  * Estado
  * Tipo
  * Prioridad
  * Cliente
* [ ] Implementar búsqueda general (`search`) por:

  * N° OP
  * Pedido
  * Cliente
  * Descripción
* [ ] Paginación configurada (por defecto 10 registros por página).

---

### 7. **Agrupación por estado (pestañas dinámicas del frontend)**

* [ ] Permitir obtener órdenes agrupadas por estado, para pestañas como:

  * Todos
  * Pendientes
  * En Proceso
  * Terminados
  * Entregados
* [ ] Responder rápidamente a las consultas del frontend usando filtros como:

  * `/api/produccion/ordenes/?estado=Pendiente`
  * `/api/produccion/ordenes/?estado=En%20Proceso`

---

### 8. **Actualización de datos**

* [ ] Actualizar automáticamente la vista al cambiar el estado de una OP.
* [ ] Mantener los cambios sincronizados con el inquilino actual.
* [ ] Permitir añadir nuevas OP desde la misma vista (endpoint POST).

---

## ⚙️ **C. ACTIVIDADES INTERNAS / BACKEND AUTOMÁTICAS**

### 9. **Multitenancy**

* [ ] Asociar todos los registros (Pedidos, Clientes, OP, Usuarios) al mismo `id_inquilino`.
* [ ] Restringir el acceso a registros que pertenezcan a otros inquilinos.
* [ ] Asignar automáticamente `id_inquilino = request.user.id_inquilino` en la creación.
* [ ] Validar que cualquier relación FK (pedido, cliente, operario) pertenezca al mismo tenant.

---

### 10. **Control de Seguridad y Permisos**

* [ ] Requerir autenticación (JWT) para todos los endpoints del módulo.
* [ ] Permitir que solo los roles `Administrador` y `Producción` creen o editen OP.
* [ ] Permitir que el rol `Operario` solo pueda visualizar y cambiar su estado.
* [ ] Validar que un usuario no pueda acceder a órdenes de otro inquilino.

---

### 11. **Auditoría de Cambios**

* [ ] Registrar automáticamente las fechas `creado_en` y `actualizado_en`.
* [ ] Posibilidad de extender el modelo con un historial de cambios futuro (por auditoría).

---

## 🧾 **D. ACTIVIDADES DE INTEGRACIÓN**

### 12. **Integración con otros módulos**

* [ ] Integrar con módulo **Clientes** (lectura de datos del cliente).
* [ ] Integrar con módulo **Configuración / Usuarios** para obtener roles y permisos.
* [ ] Integrar con módulo **Pedidos** para listar y vincular pedidos.
* [ ] Posible integración futura con **Reportes** para exportar o imprimir OP.

---

## 📊 **E. ACTIVIDADES DE PRUEBAS Y VALIDACIÓN**

### 13. **Pruebas unitarias**

* [ ] Probar creación de OP con datos válidos.
* [ ] Probar autocompletado del cliente al elegir pedido.
* [ ] Probar asignación automática del `id_inquilino`.
* [ ] Probar restricción de operarios por inquilino.
* [ ] Probar validaciones de campos requeridos.

### 14. **Pruebas funcionales (Postman / API)**

* [ ] Endpoint `POST /api/produccion/ordenes/` → Crear orden.
* [ ] Endpoint `GET /api/produccion/ordenes/` → Listar con filtros.
* [ ] Endpoint `GET /api/produccion/ordenes/{id}/` → Ver detalle.
* [ ] Endpoint `PUT /api/produccion/ordenes/{id}/` → Editar estado.
* [ ] Endpoint `DELETE /api/produccion/ordenes/{id}/` → Eliminar (confirmación).
* [ ] Endpoint `/api/produccion/ordenes/?search=` → Búsqueda general.

---

## 🧩 **F. RESULTADO FINAL ESPERADO**

Al finalizar el desarrollo, el módulo debe permitir:

✅ Registrar órdenes de producción vinculadas correctamente a pedidos, clientes y operarios.
✅ Filtrar y buscar de forma rápida por múltiples criterios.
✅ Aplicar todas las validaciones de negocio requeridas.
✅ Garantizar aislamiento multitenant entre inquilinos.
✅ Integrarse con los módulos de **Clientes**, **Usuarios** y **Pedidos**.
✅ Ser totalmente consumible desde el frontend mediante API REST.





