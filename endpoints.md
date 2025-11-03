# 🚀 API Endpoints - Sistema de Gestión de Producción

## 📋 Información General

- **Base URL**: `http://127.0.0.1:8000`
- **Autenticación**: JWT (JSON Web Tokens)
- **Content-Type**: `application/json`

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
    "descripcion": "Pedido de enmarcado de fotografías",
    "id_inmobiliaria": 1
}
```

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
    "descripcion": "Pedido actualizado",
    "id_inmobiliaria": 1
}
```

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
    "fecha_estimada": "2023-12-31"
}
```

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
    "numero_op": "OP-001-UPDATED",
    "pedido": 1,
    "tipo": "Enmarcado",
    "descripcion": "Descripción actualizada",
    "estado": "En Proceso",
    "prioridad": "Alta",
    "operario": 1,
    "fecha_estimada": "2023-12-31"
}
```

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
Authorization: Bearer {access_token}
```

#### Filtrar por Prioridad
```http
GET /api/produccion/ordenes/?prioridad=Alta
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
GET /api/produccion/ordenes/?fecha_estimada__gte=2023-12-01
GET /api/produccion/ordenes/?fecha_estimada__lte=2023-12-31
GET /api/produccion/ordenes/?fecha_estimada__gte=2023-12-01&fecha_estimada__lte=2023-12-31
Authorization: Bearer {access_token}
```

#### Búsqueda General
```http
GET /api/produccion/ordenes/?search=OP-001
GET /api/produccion/ordenes/?search=PED-001
GET /api/produccion/ordenes/?search=Juan
Authorization: Bearer {access_token}
```

#### Filtros Combinados
```http
GET /api/produccion/ordenes/?estado=Pendiente&prioridad=Alta&search=OP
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

- Todos los endpoints requieren autenticación JWT
- Los usuarios solo pueden acceder a datos de su inmobiliaria
- Los tokens tienen tiempo de expiración
- Usar HTTPS en producción

---

## 📊 Resumen de Endpoints

| App | Método | Endpoint | Descripción |
|-----|--------|----------|-------------|
| Auth | POST | `/api/token/` | Obtener token |
| Auth | POST | `/api/token/refresh/` | Refrescar token |
| Pedidos | GET | `/api/pedidos/` | Listar pedidos |
| Pedidos | POST | `/api/pedidos/` | Crear pedido |
| Pedidos | GET | `/api/pedidos/{id}/` | Detalle pedido |
| Pedidos | PUT | `/api/pedidos/{id}/` | Actualizar pedido |
| Pedidos | PATCH | `/api/pedidos/{id}/` | Actualizar parcial |
| Pedidos | DELETE | `/api/pedidos/{id}/` | Eliminar pedido |
| Producción | GET | `/api/produccion/ordenes/` | Listar órdenes |
| Producción | POST | `/api/produccion/ordenes/` | Crear orden |
| Producción | GET | `/api/produccion/ordenes/{id}/` | Detalle orden |
| Producción | PUT | `/api/produccion/ordenes/{id}/` | Actualizar orden |
| Producción | PATCH | `/api/produccion/ordenes/{id}/` | Actualizar parcial |
| Producción | DELETE | `/api/produccion/ordenes/{id}/` | Eliminar orden |
| Producción | GET | `/api/produccion/ordenes/dashboard/` | Dashboard |

**Total: 15 Endpoints**