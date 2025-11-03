# 🔧 Guía de Configuración CustomUser

## 📋 Resumen de la Solución

Sistema de autenticación integrado usando `CustomUser` que extiende `AbstractUser` con campos específicos del negocio (`rol`, `id_inmobiliaria`, `nombre_completo`).

## ✅ Características Implementadas

- ✅ Autenticación JWT integrada con multitenancy
- ✅ Filtros automáticos por inmobiliaria en API y Admin
- ✅ Panel de administración con seguridad mejorada
- ✅ Usuarios de ejemplo para testing

---

## 🚀 Pasos de Configuración

### 1. **Backup de la Base de Datos**
```bash
# Crear backup antes de migrar
python manage.py dumpdata > backup_before_migration.json
```

### 2. **Aplicar las Migraciones Iniciales**
```bash
# Crear las migraciones para el nuevo CustomUser
python manage.py makemigrations base

# Aplicar las migraciones
python manage.py migrate
```

### 3. **Crear Usuarios de Ejemplo**
```bash
# Crear usuarios de ejemplo para testing
python migrate_users.py
```

### 4. **Verificar la Configuración**
```bash
# Acceder al shell de Django
python manage.py shell

# Verificar que los usuarios se crearon correctamente
from base.models import CustomUser
print(f"Usuarios creados: {CustomUser.objects.count()}")

# Verificar que tienen inmobiliaria asignada
users_with_inmobiliaria = CustomUser.objects.filter(id_inmobiliaria__isnull=False)
print(f"Usuarios con inmobiliaria: {users_with_inmobiliaria.count()}")
```

### 5. **Probar Autenticación JWT**
```bash
# Probar login con el nuevo sistema
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

### 6. **Limpiar Modelo Deprecated (Opcional)**
Una vez verificado que todo funciona:

```python
# En base/models.py - eliminar el modelo Usuario deprecated
# En base/admin.py - eliminar UsuarioDeprecatedAdmin
```

---

## 🔑 Credenciales por Defecto

### Superusuario Creado Automáticamente:
- **Username**: `admin`
- **Password**: `admin123`
- **Email**: `admin@sistema.com`

### Usuarios Migrados:
- **Password temporal**: `temporal123`
- **Username**: Basado en el email (parte antes del @)

⚠️ **IMPORTANTE**: Cambiar todas las contraseñas inmediatamente después de la migración.

---

## 🧪 Verificaciones Post-Migración

### 1. **Probar Filtros Multitenant**
```python
# En el shell de Django
from django.contrib.auth import get_user_model
from produccion.models import OrdenProduccion

User = get_user_model()
user = User.objects.first()

# Verificar que el usuario tiene inmobiliaria
print(f"Usuario: {user.username}")
print(f"Inmobiliaria: {user.id_inmobiliaria}")

# Probar filtro en órdenes
ordenes = OrdenProduccion.objects.filter(id_inmobiliaria=user.id_inmobiliaria)
print(f"Órdenes del usuario: {ordenes.count()}")
```

### 2. **Probar API Endpoints**
```bash
# Obtener token
TOKEN=$(curl -s -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}' | \
  python -c "import sys, json; print(json.load(sys.stdin)['access'])")

# Probar endpoint de órdenes
curl -H "Authorization: Bearer $TOKEN" \
  http://127.0.0.1:8000/api/produccion/ordenes/
```

### 3. **Probar Panel de Administración**
1. Ir a `http://127.0.0.1:8000/admin/`
2. Login con `admin` / `admin123`
3. Verificar que solo se muestran datos de la inmobiliaria del usuario

---

## 🔧 Cambios Realizados

### Archivos Modificados:
- ✅ `base/models.py` - Agregado CustomUser
- ✅ `core/settings.py` - Configurado AUTH_USER_MODEL
- ✅ `base/admin.py` - Admin personalizado para CustomUser
- ✅ `produccion/models.py` - Actualizada referencia a User
- ✅ `produccion/admin.py` - Actualizada referencia a CustomUser
- ✅ `produccion/serializers.py` - Actualizada referencia a User

### Archivos Creados:
- ✅ `migrate_users.py` - Script de migración de datos
- ✅ `SETUP_CUSTOMUSER.md` - Esta guía

---

## 🚨 Troubleshooting

### Error: "No such table: base_customuser"
```bash
# Aplicar migraciones
python manage.py migrate
```

### Error: "CustomUser has no attribute 'id_inmobiliaria'"
```bash
# Verificar que las migraciones se aplicaron
python manage.py showmigrations base
```

### Error: "Authentication failed"
```bash
# Verificar credenciales del superusuario
python manage.py shell
from base.models import CustomUser
user = CustomUser.objects.filter(is_superuser=True).first()
print(f"Superuser: {user.username}")
```

### API devuelve resultados vacíos
```python
# Verificar que el usuario tiene inmobiliaria asignada
user = CustomUser.objects.get(username='admin')
print(f"Inmobiliaria: {user.id_inmobiliaria}")

# Si es None, asignar una inmobiliaria
from base.models import Inmobiliaria
inmobiliaria = Inmobiliaria.objects.first()
user.id_inmobiliaria = inmobiliaria
user.save()
```

---

## 🎯 Beneficios Obtenidos

✅ **Autenticación Integrada**: `request.user` ahora tiene acceso directo a `id_inmobiliaria`
✅ **Filtros Multitenant**: Funcionan automáticamente en API y Admin
✅ **JWT Compatible**: Mantiene compatibilidad total con autenticación JWT
✅ **Admin Mejorado**: Panel de administración con filtros automáticos
✅ **Escalabilidad**: Base sólida para futuras funcionalidades

---

## 📞 Soporte

Si encuentras problemas durante la migración:

1. Verificar logs de Django
2. Revisar que todas las migraciones se aplicaron
3. Confirmar que el script de migración se ejecutó correctamente
4. Verificar credenciales de usuarios migrados