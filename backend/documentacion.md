# Sistema de Gestión de Producción

## 1. Descripción General del Proyecto

El Sistema de Gestión de Producción es una aplicación web desarrollada con Django y Django REST Framework que permite administrar pedidos y órdenes de producción para empresas inmobiliarias. El sistema facilita el seguimiento de pedidos de clientes y la gestión del flujo de trabajo de producción, permitiendo una mejor organización y control de los procesos productivos.

## 2. Requisitos del Sistema

- Python 3.8 o superior
- Django 5.0.6
- Django REST Framework 3.15.0
- Base de datos SQLite (por defecto) o PostgreSQL (opcional)
- Navegador web moderno (Chrome, Firefox, Edge, Safari)

## 3. Instrucciones de Instalación y Configuración

### Instalación

1. Clonar el repositorio:
   ```bash
   git clone <url-del-repositorio>
   cd Produccion/backend
   ```

2. Crear y activar un entorno virtual:
   ```bash
   # En Windows
   python -m venv env
   env\Scripts\activate

   # En macOS/Linux
   python3 -m venv env
   source env/bin/activate
   ```

3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

4. Aplicar migraciones:
   ```bash
   python manage.py migrate
   ```

5. Crear un superusuario:
   ```bash
   python manage.py createsuperuser
   ```

6. Iniciar el servidor de desarrollo:
   ```bash
   python manage.py runserver
   ```

### Configuración

El proyecto utiliza variables de entorno para configuraciones sensibles. Cree un archivo `.env` en la raíz del proyecto con las siguientes variables:

```
SECRET_KEY=your_secret_key
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3
# Para PostgreSQL: DATABASE_URL=postgres://user:password@localhost:5432/dbname
```

## 4. Estructura de Directorios

```
backend/
├── base/                  # Aplicación base con modelos comunes
│   ├── migrations/        # Migraciones de la base de datos
│   ├── models.py          # Modelos de Cliente, Inmobiliaria y Usuario
│   └── admin.py           # Configuración del panel de administración
├── core/                  # Configuración principal del proyecto
│   ├── settings.py        # Configuración de Django
│   ├── urls.py            # URLs principales
│   └── wsgi.py            # Configuración WSGI
├── pedidos/               # Aplicación de gestión de pedidos
│   ├── migrations/        # Migraciones de la base de datos
│   ├── models.py          # Modelo de Pedido
│   ├── serializers.py     # Serializadores para la API
│   ├── views.py           # Vistas y ViewSets
│   └── urls.py            # Configuración de URLs
├── produccion/            # Aplicación de gestión de producción
│   ├── migrations/        # Migraciones de la base de datos
│   ├── models.py          # Modelo de OrdenProduccion
│   ├── serializers.py     # Serializadores para la API
│   ├── views.py           # Vistas y ViewSets
│   └── urls.py            # Configuración de URLs
├── manage.py              # Script de gestión de Django
└── requirements.txt       # Dependencias del proyecto
```

## 5. Guía de Uso

### Panel de Administración

1. Acceda al panel de administración en `http://127.0.0.1:8000/admin/` con las credenciales del superusuario.
2. Desde aquí puede gestionar:
   - Clientes
   - Inmobiliarias
   - Pedidos
   - Órdenes de Producción

### API REST

La API proporciona endpoints para gestionar pedidos y órdenes de producción:

#### Autenticación

La API utiliza JWT (JSON Web Tokens) para la autenticación:

```
POST /api/token/ - Obtener token de acceso
POST /api/token/refresh/ - Refrescar token
```

## 6. Endpoints Disponibles

### Pedidos

```
GET /api/pedidos/ - Listar todos los pedidos
POST /api/pedidos/ - Crear un nuevo pedido
GET /api/pedidos/{id}/ - Obtener detalles de un pedido específico
PUT /api/pedidos/{id}/ - Actualizar un pedido completo
PATCH /api/pedidos/{id}/ - Actualizar parcialmente un pedido
DELETE /api/pedidos/{id}/ - Eliminar un pedido
```

### Órdenes de Producción

```
GET /api/produccion/ordenes/ - Listar todas las órdenes de producción
POST /api/produccion/ordenes/ - Crear una nueva orden de producción
GET /api/produccion/ordenes/{id}/ - Obtener detalles de una orden específica
PUT /api/produccion/ordenes/{id}/ - Actualizar una orden completa
PATCH /api/produccion/ordenes/{id}/ - Actualizar parcialmente una orden
DELETE /api/produccion/ordenes/{id}/ - Eliminar una orden
GET /api/produccion/ordenes/dashboard/ - Obtener estadísticas del dashboard
```

## 7. Ejemplos de Código Relevantes

### Crear un Pedido

```python
# Ejemplo de solicitud POST a /api/pedidos/
{
    "codigo": "PED-001",
    "cliente": 1,
    "descripcion": "Pedido de enmarcado de fotografías",
    "id_inmobiliaria": 1
}
```

### Crear una Orden de Producción

```python
# Ejemplo de solicitud POST a /api/produccion/ordenes/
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

## 8. Información sobre Dependencias

El proyecto utiliza las siguientes dependencias principales:

- **Django (5.0.6)**: Framework web de alto nivel para desarrollo rápido y limpio.
- **Django REST Framework (3.15.0)**: Potente y flexible toolkit para construir APIs web.
- **djangorestframework-simplejwt (5.3.0)**: Proporciona autenticación JWT para Django REST Framework.
- **django-filter (23.5)**: Permite filtrar conjuntos de datos basados en parámetros de usuario.
- **python-dotenv (1.0.0)**: Carga variables de entorno desde archivos .env.

## 9. Licencia del Proyecto

Este proyecto está licenciado bajo los términos de la licencia MIT. Consulte el archivo LICENSE para más detalles.

---

© 2023 Sistema de Gestión de Producción. Todos los derechos reservados.