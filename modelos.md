# 📊 Modelos del Sistema - Gestión de Producción Multitenant

## 📋 Información General

Este documento describe todos los modelos del sistema, incluyendo los modelos personalizados y los que vienen por defecto en Django. El sistema implementa una arquitectura multitenant basada en el concepto de **inquilinos**.

---

## 🏗️ Arquitectura de Modelos

```
Django Auth Models (Built-in)
├── User (AbstractUser) → CustomUser
├── Group
├── Permission
└── ContentType

Custom Models
├── base/
│   ├── Inquilino (Tenant principal)
│   ├── CustomUser (Usuario extendido)
│   └── Cliente
├── pedidos/
│   └── Pedido
└── produccion/
    └── OrdenProduccion
```

---

## 🔧 Modelos de Django (Built-in)

### 1. **User (Extendido como CustomUser)**
- **App**: `django.contrib.auth`
- **Descripción**: Modelo base de usuario de Django, extendido como `CustomUser`
- **Relación**: Padre de `CustomUser`

### 2. **Group**
- **App**: `django.contrib.auth`
- **Descripción**: Grupos de permisos para usuarios
- **Campos principales**: `name`, `permissions`

### 3. **Permission**
- **App**: `django.contrib.auth`
- **Descripción**: Permisos específicos del sistema
- **Campos principales**: `name`, `content_type`, `codename`

### 4. **ContentType**
- **App**: `django.contrib.contenttypes`
- **Descripción**: Referencia a modelos del sistema
- **Campos principales**: `app_label`, `model`

---

## 🏢 App: Base

### 1. **Inquilino** (Tenant Principal)

```python
class Inquilino(models.Model):
    nombre = models.CharField(max_length=100)
    ruc = models.CharField(max_length=20)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)
```

**Información del Modelo:**
- **App**: `base`
- **Tabla**: `base_inquilino`
- **Descripción**: Entidad principal del sistema multitenant
- **Dependencias**: Ninguna (modelo raíz)
- **Relaciones**:
  - `usuarios` → `CustomUser` (OneToMany)
  - `clientes` → `Cliente` (OneToMany)
  - `pedidos` → `Pedido` (OneToMany)
  - `ordenes` → `OrdenProduccion` (OneToMany)

**Campos:**
| Campo | Tipo | Descripción | Restricciones |
|-------|------|-------------|---------------|
| `id` | AutoField | Clave primaria | PK, Auto |
| `nombre` | CharField | Nombre del inquilino | max_length=100 |
| `ruc` | CharField | RUC/NIT del inquilino | max_length=20 |
| `direccion` | CharField | Dirección física | max_length=200 |
| `telefono` | CharField | Teléfono de contacto | max_length=20 |

---

### 2. **CustomUser** (Usuario Extendido)

```python
class CustomUser(AbstractUser):
    nombre_completo = models.CharField(max_length=100, blank=True)
    rol = models.CharField(max_length=20, choices=ROL_CHOICES, default='Operario')
    id_inquilino = models.ForeignKey(Inquilino, on_delete=models.CASCADE, ...)
```

**Información del Modelo:**
- **App**: `base`
- **Tabla**: `base_customuser`
- **Descripción**: Usuario del sistema con campos adicionales de negocio
- **Hereda de**: `django.contrib.auth.AbstractUser`
- **Dependencias**: `Inquilino`
- **Configuración**: `AUTH_USER_MODEL = 'base.CustomUser'`

**Campos Heredados de AbstractUser:**
| Campo | Tipo | Descripción |
|-------|------|-------------|
| `username` | CharField | Nombre de usuario único |
| `email` | EmailField | Correo electrónico |
| `first_name` | CharField | Primer nombre |
| `last_name` | CharField | Apellido |
| `is_staff` | BooleanField | Acceso al admin |
| `is_active` | BooleanField | Usuario activo |
| `is_superuser` | BooleanField | Superusuario |
| `date_joined` | DateTimeField | Fecha de registro |
| `last_login` | DateTimeField | Último login |

**Campos Personalizados:**
| Campo | Tipo | Descripción | Restricciones |
|-------|------|-------------|---------------|
| `nombre_completo` | CharField | Nombre completo del usuario | max_length=100, blank=True |
| `rol` | CharField | Rol en el sistema | choices=ROL_CHOICES, default='Operario' |
| `id_inquilino` | ForeignKey | Inquilino al que pertenece | → Inquilino, CASCADE, null=True |

**Opciones de Rol:**
- `Administrador`: Acceso completo al sistema
- `Ventas`: Gestión de pedidos y clientes
- `Producción`: Gestión de órdenes de producción
- `Operario`: Ejecución de órdenes asignadas

---

### 3. **Cliente**

```python
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    documento = models.CharField(max_length=20)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()
    direccion = models.CharField(max_length=200)
    id_inquilino = models.ForeignKey(Inquilino, on_delete=models.CASCADE, ...)
```

**Información del Modelo:**
- **App**: `base`
- **Tabla**: `base_cliente`
- **Descripción**: Clientes del sistema por inquilino
- **Dependencias**: `Inquilino`
- **Relaciones**:
  - `pedidos` → `Pedido` (OneToMany)
  - `ordenes` → `OrdenProduccion` (OneToMany)

**Campos:**
| Campo | Tipo | Descripción | Restricciones |
|-------|------|-------------|---------------|
| `id` | AutoField | Clave primaria | PK, Auto |
| `nombre` | CharField | Nombre del cliente | max_length=100 |
| `documento` | CharField | Documento de identidad | max_length=20 |
| `tipo` | CharField | Tipo de cliente | choices=TIPO_CHOICES |
| `telefono` | CharField | Teléfono de contacto | max_length=20 |
| `email` | EmailField | Correo electrónico | - |
| `direccion` | CharField | Dirección del cliente | max_length=200 |
| `id_inquilino` | ForeignKey | Inquilino propietario | → Inquilino, CASCADE |

**Tipos de Cliente:**
- `Particular`: Cliente individual
- `Colegio`: Institución educativa
- `Empresa`: Empresa corporativa

---

## 📦 App: Pedidos

### 1. **Pedido**

```python
class Pedido(models.Model):
    codigo = models.CharField(max_length=20, unique=True)
    cliente = models.ForeignKey('base.Cliente', on_delete=models.PROTECT)
    descripcion = models.TextField(null=True, blank=True)
    fecha_creacion = models.DateField(auto_now_add=True)
    id_inquilino = models.ForeignKey('base.Inquilino', on_delete=models.CASCADE)
```

**Información del Modelo:**
- **App**: `pedidos`
- **Tabla**: `pedidos_pedido`
- **Descripción**: Pedidos realizados por clientes
- **Dependencias**: `Cliente`, `Inquilino`
- **Relaciones**:
  - `ordenes` → `OrdenProduccion` (OneToMany)

**Campos:**
| Campo | Tipo | Descripción | Restricciones |
|-------|------|-------------|---------------|
| `id` | AutoField | Clave primaria | PK, Auto |
| `codigo` | CharField | Código único del pedido | max_length=20, unique=True |
| `cliente` | ForeignKey | Cliente que realiza el pedido | → Cliente, PROTECT |
| `descripcion` | TextField | Descripción del pedido | null=True, blank=True |
| `fecha_creacion` | DateField | Fecha de creación | auto_now_add=True |
| `id_inquilino` | ForeignKey | Inquilino propietario | → Inquilino, CASCADE |

**Validaciones:**
- El código debe ser único en todo el sistema
- El cliente debe pertenecer al mismo inquilino
- La fecha de creación se asigna automáticamente

---

## 🏭 App: Producción

### 1. **OrdenProduccion**

```python
class OrdenProduccion(models.Model):
    numero_op = models.CharField(max_length=20, unique=True)
    pedido = models.ForeignKey(Pedido, on_delete=models.PROTECT, ...)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, ...)
    descripcion = models.TextField()
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, ...)
    prioridad = models.CharField(max_length=20, choices=PRIORIDAD_CHOICES, ...)
    operario = models.ForeignKey(settings.AUTH_USER_MODEL, ...)
    fecha_estimada = models.DateField()
    id_inquilino = models.ForeignKey(Inquilino, on_delete=models.CASCADE, ...)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)
```

**Información del Modelo:**
- **App**: `produccion`
- **Tabla**: `produccion_ordenproduccion`
- **Descripción**: Órdenes de producción del sistema
- **Dependencias**: `Pedido`, `Cliente`, `CustomUser`, `Inquilino`
- **Relaciones**: Ninguna (modelo hoja)

**Campos:**
| Campo | Tipo | Descripción | Restricciones |
|-------|------|-------------|---------------|
| `id` | AutoField | Clave primaria | PK, Auto |
| `numero_op` | CharField | Número único de la orden | max_length=20, unique=True |
| `pedido` | ForeignKey | Pedido asociado | → Pedido, PROTECT |
| `cliente` | ForeignKey | Cliente (autocompletado) | → Cliente, PROTECT |
| `descripcion` | TextField | Descripción del trabajo | - |
| `tipo` | CharField | Tipo de trabajo | choices=TIPO_CHOICES |
| `estado` | CharField | Estado actual | choices=ESTADO_CHOICES, default='Pendiente' |
| `prioridad` | CharField | Prioridad de ejecución | choices=PRIORIDAD_CHOICES, default='Normal' |
| `operario` | ForeignKey | Operario asignado | → CustomUser, PROTECT, limit_choices_to={'rol': 'Operario'} |
| `fecha_estimada` | DateField | Fecha estimada de entrega | - |
| `id_inquilino` | ForeignKey | Inquilino propietario | → Inquilino, CASCADE |
| `creado_en` | DateTimeField | Fecha de creación | auto_now_add=True |
| `actualizado_en` | DateTimeField | Última actualización | auto_now=True |

**Tipos de Trabajo:**
- `Enmarcado`: Enmarcado de fotografías
- `Minilab`: Revelado e impresión
- `Graduación`: Fotografías de graduación
- `Corte Láser`: Corte láser de materiales
- `Edición Digital`: Edición digital de imágenes
- `Otro`: Otros tipos de trabajo

**Estados de Orden:**
- `Pendiente`: Orden creada, pendiente de iniciar
- `En Proceso`: Orden en ejecución
- `Terminado`: Orden completada
- `Entregado`: Orden entregada al cliente

**Prioridades:**
- `Baja`: Prioridad baja
- `Normal`: Prioridad normal (por defecto)
- `Media`: Prioridad media
- `Alta`: Prioridad alta

**Lógica de Negocio:**
- El cliente se autocompleta según el pedido seleccionado
- Solo se pueden asignar operarios del mismo inquilino
- El número de OP debe ser único en todo el sistema

---

## 🔗 Diagrama de Relaciones

```
Inquilino (1) ──────┬─── (N) CustomUser
    │               ├─── (N) Cliente
    │               ├─── (N) Pedido
    │               └─── (N) OrdenProduccion
    │
Cliente (1) ─────────┬─── (N) Pedido
    │               └─── (N) OrdenProduccion
    │
Pedido (1) ──────────── (N) OrdenProduccion
    │
CustomUser (1) ─────────── (N) OrdenProduccion
                          (como operario)
```

---

## 📊 Resumen de Modelos

| Modelo | App | Tabla | Dependencias | Relaciones Salientes |
|--------|-----|-------|--------------|---------------------|
| `Inquilino` | base | base_inquilino | - | 4 (usuarios, clientes, pedidos, órdenes) |
| `CustomUser` | base | base_customuser | Inquilino | 1 (órdenes como operario) |
| `Cliente` | base | base_cliente | Inquilino | 2 (pedidos, órdenes) |
| `Pedido` | pedidos | pedidos_pedido | Cliente, Inquilino | 1 (órdenes) |
| `OrdenProduccion` | produccion | produccion_ordenproduccion | Pedido, Cliente, CustomUser, Inquilino | - |

---

## 🔧 Configuraciones Especiales

### AUTH_USER_MODEL
```python
# settings.py
AUTH_USER_MODEL = 'base.CustomUser'
```

### Restricciones de Integridad
- **PROTECT**: `Pedido → Cliente`, `OrdenProduccion → Pedido/Cliente/Operario`
- **CASCADE**: Todos los modelos → `Inquilino`

### Índices Automáticos
- Claves primarias: Todos los modelos
- Claves foráneas: Todas las relaciones
- Campos únicos: `codigo` (Pedido), `numero_op` (OrdenProduccion)

### Validaciones a Nivel de Modelo
- **Pedido**: Código único, cliente del mismo inquilino
- **OrdenProduccion**: Número OP único, operario con rol correcto, autocompletado de cliente

---

## 🚀 Funcionalidades Multitenant

Todos los modelos personalizados implementan multitenancy a través del campo `id_inquilino`:

1. **Aislamiento de datos**: Cada inquilino solo ve sus propios datos
2. **Asignación automática**: El `id_inquilino` se asigna automáticamente
3. **Validaciones cruzadas**: Las relaciones se validan dentro del mismo inquilino
4. **Filtros automáticos**: Los querysets se filtran por inquilino automáticamente

Este diseño garantiza la separación completa de datos entre diferentes inquilinos del sistema.