


## 🧠 PROMPT PARA TRAE

Desarrolla **solo el backend** (sin frontend) de un **Módulo de Producción** como el mostrado en la imagen adjunta.
El objetivo es construir una **API REST completa** con Django + Django REST Framework (DRF), siguiendo un diseño **multitenant**, donde cada registro pertenece a una `Inmobiliaria` (empresa).

---

### 🧩 CONTEXTO GENERAL

El sistema es parte de un ERP modular.
Este módulo corresponde a la **gestión de órdenes de producción** y depende de otras apps (Clientes y Configuración), que puedes simular con modelos simples dentro del mismo proyecto.

---

### ⚙️ TECNOLOGÍAS

* **Python 3.11**
* **Django 5.x**
* **Django REST Framework 3.15**
* **django-filter**
* Base de datos: **PostgreSQL**
* Autenticación: **JWT (SimpleJWT)**
* Estructura modular por apps.

---

### 🏗️ ESTRUCTURA DEL PROYECTO

```
backend/
│
├── core/                # Configuración general del proyecto
│
├── base/                # App auxiliar con modelos simples para dependencias
│   ├── models.py        # Inmobiliaria, Cliente, Usuario
│
├── produccion/          # App principal del módulo Producción
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── filters.py
│   ├── urls.py
│
└── manage.py
```

---

### 🧱 APP `base`

Debe incluir modelos simples de apoyo para simular dependencias:

**`Inmobiliaria`**

* nombre, ruc, direccion, telefono

**`Cliente`**

* nombre, documento, tipo (Particular/Colegio/Empresa), telefono, email, direccion,
  `id_inmobiliaria (FK → Inmobiliaria)`

**`Usuario`**

* nombre_completo, email, rol (Administrador/Ventas/Producción/Operario),
  `id_inmobiliaria (FK → Inmobiliaria)`

---

### 🧾 APP `produccion` (principal)

#### 📘 Modelo: `OrdenProduccion`

Campos:

| Campo                          | Tipo              | Descripción                                                          |
| ------------------------------ | ----------------- | -------------------------------------------------------------------- |
| `numero_op`                    | CharField         | Ej: "OP-2024-001"                                                    |
| `pedido`                       | CharField         | Ej: "PED-001"                                                        |
| `cliente`                      | FK a Cliente      | Cliente asociado                                                     |
| `descripcion`                  | TextField         | Descripción del trabajo                                              |
| `tipo`                         | ChoiceField       | (Enmarcado, Minilab, Graduación, Corte Láser, Edición Digital, Otro) |
| `estado`                       | ChoiceField       | (Pendiente, En Proceso, Terminado, Entregado)                        |
| `prioridad`                    | ChoiceField       | (Baja, Normal, Media, Alta)                                          |
| `operario`                     | FK a Usuario      | Solo usuarios con rol "Operario"                                     |
| `fecha_estimada`               | DateField         | Fecha límite estimada                                                |
| `id_inmobiliaria`              | FK a Inmobiliaria | Para el multitenant                                                  |
| `creado_en` / `actualizado_en` | DateTime          | Automáticos                                                          |

#### ⚙️ Validaciones:

* Todos los campos requeridos deben estar completos.
* `numero_op` debe ser único.
* `operario` solo puede ser un usuario con rol `"Operario"`.
* Filtro automático por `id_inmobiliaria` del usuario autenticado.

---

### 📦 SERIALIZER

* Validar campos requeridos.
* Mostrar campos anidados: `cliente_nombre`, `operario_nombre`.
* Aceptar operaciones CRUD completas.

---

### 🔍 FILTROS Y BÚSQUEDA

Implementar `django-filter` + `SearchFilter` para:

* Buscar por: `numero_op`, `cliente__nombre`, `pedido`, `descripcion`.
* Filtrar por: `estado`, `tipo`, `prioridad`, `cliente`.

---

### 🚀 VISTAS Y ENDPOINTS (REST)

`OrdenProduccionViewSet` con los siguientes endpoints:

| Método | Endpoint                        | Descripción                              |
| ------ | ------------------------------- | ---------------------------------------- |
| GET    | `/api/produccion/ordenes/`      | Listar todas las órdenes                 |
| POST   | `/api/produccion/ordenes/`      | Crear una nueva orden                    |
| GET    | `/api/produccion/ordenes/{id}/` | Ver detalle de una orden                 |
| PUT    | `/api/produccion/ordenes/{id}/` | Editar una orden                         |
| DELETE | `/api/produccion/ordenes/{id}/` | Eliminar una orden (confirmación previa) |

Ejemplos de uso:

* `/api/produccion/ordenes/?estado=Pendiente`
* `/api/produccion/ordenes/?search=colegio`

---

### 🧭 FUNCIONALIDAD QUE SE DEBE LOGRAR (según imagen)

El backend debe permitir mostrar en el frontend una vista con columnas:

| N° OP | Pedido | Cliente | Descripción | Tipo | Estado | Prioridad | Operario | Fecha Estimada | Acciones |

Y debe soportar las pestañas automáticas:

* Todos
* Pendientes
* En Proceso
* Terminados
* Entregados

Además, el backend debe permitir registrar nuevas OP, editar o eliminar existentes, y filtrar fácilmente desde la API.

---

### 🧰 REQUISITOS TÉCNICOS EXTRA

* Paginación estándar DRF (`PAGE_SIZE = 10`)
* Select dinámico de operarios (`limit_choices_to={'rol': 'Operario'}`)
* Filtro por tenant (`id_inmobiliaria`)
* Respuestas JSON bien formateadas (sin HTML)
* Compatible con `Postman` para pruebas

---

### 📦 OPCIONAL (si deseas ampliar)

* Implementar semilla inicial (`seed_produccion`) con algunos registros de prueba.
* Crear endpoint `/api/produccion/dashboard/` para obtener conteo de órdenes por estado.

---

### 🎯 OBJETIVO FINAL

El resultado debe permitir que el frontend (como el mostrado en la imagen) consuma la API REST de manera directa para:

* Listar las órdenes por estado y prioridad.
* Registrar nuevas órdenes.
* Editar o eliminar órdenes existentes.
* Buscar por cliente o pedido.
* Mostrar solo datos pertenecientes a la inmobiliaria del usuario autenticado.

---

¿Quieres que te deje también una **versión del prompt resumida (una línea compacta)** para pegar directo en Trae sin todo el formato?
Puedo darte una versión “prompt de ejecución rápida” lista para usar.
