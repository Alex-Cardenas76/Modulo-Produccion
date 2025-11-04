# 🚀 API Endpoints - Sistema de Gestión de Producción Multitenant

## 📋 Información General

- **Base URL**: `http://127.0.0.1:8000`
- **Autenticación**: JWT (JSON Web Tokens)
- **Content-Type**: `application/json`
- **Sistema**: Multitenant basado en `id_inquilino`

## 🏢 Arquitectura Multitenant

Este sistema implementa multitenancy donde cada usuario pertenece a un **inquilino** específico:

- **Usuarios normales**: Solo ven y pueden crear datos de su inquilino
- **Superusuarios**: Tienen acceso completo a todos los inquilinos
- **Campo `id_inquilino`**: Se asigna automáticamente, no necesita enviarse en requests

---

## 🔐 Autenticación

### Obtener Token de Acceso
```http
POST /api/token/
Content-Type: application/json

{
    "username": "tu_usuario",
    "password": "tu_contraseña"
}
```

**Respuesta:**
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### Refrescar Token
```http
POST /api/token/refresh/
Content-Type: application/json

{
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### 🔑 Credenciales por Defecto

**Superusuario:**
- Username: `admin`
- Password: `admin123`

**Usuarios de Ejemplo:**
- Username: `ventas1` / Password: `ventas123`
- Username: `produccion1` / Password: `produccion123`
- Username: `operario1` / Password: `operario123`

---

## 📋 App: Pedidos

**Base URL**: `/api/pedidos/`

### 1. Listar Todos los Pedidos
```http
GET /api/pedidos/
Authorization: Bearer {access_token}
```

### 2. Crear Nuevo Pedido
```http
POST /api/pedidos/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "codigo": "PED-001",
    "cliente": 1,
    "descripcion": "Pedido de enmarcado de fotografías"
}
```

**Nota**: El campo `id_inquilino` se asigna automáticamente según el usuario autenticado.

### 3. Obtener Detalle de Pedido
```http
GET /api/pedidos/{id}/
Authorization: Bearer {access_token}
```

### 4. Actualizar Pedido Completo
```http
PUT /api/pedidos/{id}/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "codigo": "PED-001-UPDATED",
    "cliente": 1,
    "descripcion": "Pedido actualizado"
}
```

**Nota**: No se puede cambiar el `id_inquilino` en actualizaciones por seguridad.

### 5. Actualizar Pedido Parcialmente
```http
PATCH /api/pedidos/{id}/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "descripcion": "Nueva descripción"
}
```

### 6. Eliminar Pedido
```http
DELETE /api/pedidos/{id}/
Authorization: Bearer {access_token}
```

### 🔍 Filtros y Búsqueda - Pedidos

#### Búsqueda General
```http
GET /api/pedidos/?search=PED-001
Authorization: Bearer {access_token}
```

---

## 🏭 App: Producción

**Base URL**: `/api/produccion/ordenes/`

### 1. Listar Todas las Órdenes
```http
GET /api/produccion/ordenes/
Authorization: Bearer {access_token}
```

### 2. Crear Nueva Orden de Producción
```http
POST /api/produccion/ordenes/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "numero_op": "OP-001",
    "pedido": 1,
    "tipo": "Enmarcado",
    "descripcion": "Enmarcado de fotografía 20x30",
    "estado": "Pendiente",
    "prioridad": "Normal",
    "operario": 1,
    "fecha_estimada": "2025-12-31"
}
```

**Notas Importantes**:
- El campo `cliente` se autocompleta automáticamente según el pedido seleccionado
- El campo `id_inquilino` se asigna automáticamente según el usuario autenticado
- Solo se muestran pedidos y operarios del mismo inquilino del usuario

### 3. Obtener Detalle de Orden
```http
GET /api/produccion/ordenes/{id}/
Authorization: Bearer {access_token}
```

### 4. Actualizar Orden Completa
```http
PUT /api/produccion/ordenes/{id}/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "numero_op": "P-31",
    "pedido": 3,
    "cliente": 3 , # este campo te falto incluir sino no funciona
    "tipo": "Graduación",
    "descripcion": "Actualización desde Postman",
    "estado": "En Proceso",
    "prioridad": "Alta",
    "operario": 4,
    "fecha_estimada": "2025-11-10"
}
```

**Nota**: El `id_inquilino` no se puede cambiar en actualizaciones por seguridad.

### 5. Actualizar Orden Parcialmente
```http
PATCH /api/produccion/ordenes/{id}/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "estado": "Terminado"
}
```

### 6. Eliminar Orden
```http
DELETE /api/produccion/ordenes/{id}/
Authorization: Bearer {access_token}
```

### 7. Dashboard de Estadísticas
```http
GET /api/produccion/ordenes/dashboard/
Authorization: Bearer {access_token}
```

**Respuesta:**
```json
{
    "pendientes": 5,
    "en_proceso": 3,
    "terminados": 2,
    "entregados": 1,
    "total": 11
}
```

### 🔍 Filtros y Búsqueda - Órdenes de Producción

#### Filtrar por Estado
```http
GET /api/produccion/ordenes/?estado=Pendiente
GET /api/produccion/ordenes/?estado=En%20Proceso
GET /api/produccion/ordenes/?estado=Terminado
GET /api/produccion/ordenes/?estado=Entregado
Authorization: Bearer {access_token}
```

#### Filtrar por Tipo
```http
GET /api/produccion/ordenes/?tipo=Enmarcado
GET /api/produccion/ordenes/?tipo=Minilab
GET /api/produccion/ordenes/?tipo=Graduación
GET /api/produccion/ordenes/?tipo=Corte%20Láser
GET /api/produccion/ordenes/?tipo=Edición%20Digital
GET /api/produccion/ordenes/?tipo=Otro
Authorization: Bearer {access_token}
```

#### Filtrar por Prioridad
```http
GET /api/produccion/ordenes/?prioridad=Alta
GET /api/produccion/ordenes/?prioridad=Media
GET /api/produccion/ordenes/?prioridad=Normal
GET /api/produccion/ordenes/?prioridad=Baja
Authorization: Bearer {access_token}
```

#### Filtrar por Cliente
```http
GET /api/produccion/ordenes/?cliente=1
Authorization: Bearer {access_token}
```

#### Filtrar por Rango de Fechas
```http
GET /api/produccion/ordenes/?fecha_estimada__gte=2025-12-01
GET /api/produccion/ordenes/?fecha_estimada__lte=2025-12-31
GET /api/produccion/ordenes/?fecha_estimada__gte=2025-12-01&fecha_estimada__lte=2025-12-31
Authorization: Bearer {access_token}
```

#### Búsqueda General
```http
GET /api/produccion/ordenes/?search=OP-001 # N° orden de produccion
GET /api/produccion/ordenes/?search=PED-001 #codigo de pedido no id
GET /api/produccion/ordenes/?search=Juan #nombre de cliente
GET /api/produccion/ordenes/?search=Enmarcado # por tipo
Authorization: Bearer {access_token}
```

#### Filtros Combinados
#Tipo + Estado + Prioridad + search
```http
GET /api/produccion/ordenes/?estado=Pendiente&prioridad=Alta&search=OP
GET /api/produccion/ordenes/?tipo=Enmarcado&estado=En%20Proceso
Authorization: Bearer {access_token}
```

#### Dashboard con Filtro por Inquilino (Solo Superusuarios)
```http
GET /api/produccion/ordenes/dashboard/
GET /api/produccion/ordenes/dashboard/?inquilino_id=1
Authorization: Bearer {access_token}
```

---

## 🛡️ Panel de Administración

### Acceso al Admin
```http
GET /admin/
```

---

## 📝 Notas para Postman

### 1. Configurar Variables de Entorno
- `base_url`: `http://127.0.0.1:8000`
- `access_token`: (se obtiene del endpoint de login)

### 2. Headers Globales
```
Authorization: Bearer {{access_token}}
Content-Type: application/json
```

### 3. Flujo de Pruebas Recomendado

1. **Obtener Token**: `POST /api/token/`
2. **Crear Pedido**: `POST /api/pedidos/`
3. **Crear Orden**: `POST /api/produccion/ordenes/`
4. **Listar con Filtros**: `GET /api/produccion/ordenes/?estado=Pendiente`
5. **Actualizar Estado**: `PATCH /api/produccion/ordenes/{id}/`
6. **Ver Dashboard**: `GET /api/produccion/ordenes/dashboard/`

### 4. Códigos de Estado HTTP

- `200 OK`: Operación exitosa
- `201 Created`: Recurso creado exitosamente
- `204 No Content`: Eliminación exitosa
- `400 Bad Request`: Error en los datos enviados
- `401 Unauthorized`: Token inválido o faltante
- `403 Forbidden`: Sin permisos para la operación
- `404 Not Found`: Recurso no encontrado
- `500 Internal Server Error`: Error del servidor

---

## 🚨 Consideraciones de Seguridad

- **Autenticación JWT**: Todos los endpoints requieren token válido
- **Multitenancy**: Los usuarios solo pueden acceder a datos de su inquilino
- **Asignación automática**: El `id_inquilino` se asigna automáticamente
- **Prevención de cambios**: No se puede modificar el `id_inquilino` en actualizaciones
- **Tokens con expiración**: Access token (1 día), Refresh token (7 días)
- **HTTPS en producción**: Usar siempre conexiones seguras

## 🔒 Comportamiento por Tipo de Usuario

### Usuarios Normales
- ❌ No ven el campo `id_inquilino` en respuestas JSON
- ✅ Solo ven datos de su inquilino
- ✅ El `id_inquilino` se asigna automáticamente
- ❌ No pueden crear registros sin inquilino asignado

### Superusuarios
- ✅ Ven todos los campos incluyendo `id_inquilino`
- ✅ Pueden ver datos de todos los inquilinos
- ✅ Pueden filtrar por inquilino específico en dashboard
- ✅ Tienen permisos completos de administración

---

## 📊 Resumen de Endpoints

| App | Método | Endpoint | Descripción | Multitenant |
|-----|--------|----------|-------------|-------------|
| Auth | POST | `/api/token/` | Obtener token | - |
| Auth | POST | `/api/token/refresh/` | Refrescar token | - |
| Pedidos | GET | `/api/pedidos/` | Listar pedidos | ✅ |
| Pedidos | POST | `/api/pedidos/` | Crear pedido | ✅ |
| Pedidos | GET | `/api/pedidos/{id}/` | Detalle pedido | ✅ |
| Pedidos | PUT | `/api/pedidos/{id}/` | Actualizar pedido | ✅ |
| Pedidos | PATCH | `/api/pedidos/{id}/` | Actualizar parcial | ✅ |
| Pedidos | DELETE | `/api/pedidos/{id}/` | Eliminar pedido | ✅ |
| Producción | GET | `/api/produccion/ordenes/` | Listar órdenes | ✅ |
| Producción | POST | `/api/produccion/ordenes/` | Crear orden | ✅ |
| Producción | GET | `/api/produccion/ordenes/{id}/` | Detalle orden | ✅ |
| Producción | PUT | `/api/produccion/ordenes/{id}/` | Actualizar orden | ✅ |
| Producción | PATCH | `/api/produccion/ordenes/{id}/` | Actualizar parcial | ✅ |
| Producción | DELETE | `/api/produccion/ordenes/{id}/` | Eliminar orden | ✅ |
| Producción | GET | `/api/produccion/ordenes/dashboard/` | Dashboard | ✅ |

**Total: 15 Endpoints** | **Multitenant: 13 Endpoints**

## 🎯 Campos Automáticos

| Campo | Comportamiento | Visible para Usuario Normal |
|-------|----------------|----------------------------|
| `id_inquilino` | Se asigna automáticamente | ❌ No |
| `cliente` | Se autocompleta según pedido | ✅ Sí |
| `creado_en` | Timestamp automático | ✅ Sí |
| `actualizado_en` | Timestamp automático | ✅ Sí |

## 🔧 Validaciones Implementadas

- ✅ **Número OP único**: No se permiten duplicados
- ✅ **Operario válido**: Solo usuarios con rol "Operario"
- ✅ **Campos requeridos**: Validación de campos obligatorios
- ✅ **Relaciones válidas**: Pedido y cliente del mismo inquilino
- ✅ **Fechas válidas**: Fecha estimada no puede ser pasada

## 🚀 Funcionalidades Avanzadas

- **Autocompletado**: Cliente se completa automáticamente al seleccionar pedido
- **Filtros inteligentes**: Solo muestra opciones del inquilino del usuario
- **Dashboard dinámico**: Estadísticas en tiempo real por estado
- **Búsqueda global**: Busca en múltiples campos simultáneamente
- **Paginación**: 10 registros por página por defecto