#!/usr/bin/env python
"""
Script para crear usuarios iniciales en el sistema CustomUser
Ejecutar después de aplicar las migraciones iniciales
"""

import os
import sys
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth.hashers import make_password
from base.models import CustomUser, Inquilino

def create_sample_users():
    """Crear usuarios de ejemplo en el sistema"""
    
    print("🔄 Creando usuarios de ejemplo...")
    
    # Verificar que existe al menos un inquilino
    inquilino = Inquilino.objects.first()
    if not inquilino:
        print("❌ No se encontró ningún inquilino. Creando uno de ejemplo...")
        inquilino = Inquilino.objects.create(
            nombre="Inquilino Demo",
            ruc="12345678901",
            direccion="Av. Principal 123",
            telefono="987654321"
        )
        print(f"✅ Inquilino creado: {inquilino.nombre}")
    
    # Usuarios de ejemplo a crear
    sample_users = [
        {
            'username': 'admin',
            'email': 'admin@sistema.com',
            'nombre_completo': 'Administrador del Sistema',
            'rol': 'Administrador',
            'password': 'admin123',
            'is_staff': True,
            'is_superuser': True
        },
        {
            'username': 'ventas1',
            'email': 'ventas@inquilino.com',
            'nombre_completo': 'Juan Pérez',
            'rol': 'Ventas',
            'password': 'ventas123',
            'is_staff': False,
            'is_superuser': False
        },
        {
            'username': 'produccion1',
            'email': 'produccion@inquilino.com',
            'nombre_completo': 'María García',
            'rol': 'Producción',
            'password': 'produccion123',
            'is_staff': True,
            'is_superuser': False
        },
        {
            'username': 'operario1',
            'email': 'operario@inquilino.com',
            'nombre_completo': 'Carlos López',
            'rol': 'Operario',
            'password': 'operario123',
            'is_staff': False,
            'is_superuser': False
        }
    ]
    
    created_count = 0
    skipped_count = 0
    
    for user_data in sample_users:
        try:
            # Verificar si ya existe
            if CustomUser.objects.filter(username=user_data['username']).exists():
                print(f"⚠️  Usuario {user_data['username']} ya existe, saltando...")
                skipped_count += 1
                continue
            
            # Crear el usuario
            user = CustomUser.objects.create(
                username=user_data['username'],
                email=user_data['email'],
                nombre_completo=user_data['nombre_completo'],
                rol=user_data['rol'],
                id_inquilino=inquilino,
                password=make_password(user_data['password']),
                is_active=True,
                is_staff=user_data['is_staff'],
                is_superuser=user_data['is_superuser']
            )
            
            print(f"✅ Usuario creado: {user.username} ({user.rol})")
            created_count += 1
            
        except Exception as e:
            print(f"❌ Error creando usuario {user_data['username']}: {str(e)}")
    
    print(f"\n📊 Resumen:")
    print(f"   - Usuarios creados: {created_count}")
    print(f"   - Usuarios saltados: {skipped_count}")
    print(f"   - Total procesados: {created_count + skipped_count}")
    
    if created_count > 0:
        print(f"\n🔑 Credenciales creadas:")
        for user_data in sample_users:
            if not CustomUser.objects.filter(username=user_data['username']).exists():
                continue
            print(f"   - {user_data['username']} / {user_data['password']} ({user_data['rol']})")

def create_superuser_if_needed():
    """Crear un superusuario si no existe ninguno"""
    
    if not CustomUser.objects.filter(is_superuser=True).exists():
        print("\n🔧 No se encontró ningún superusuario, creando uno...")
        
        # Buscar un inquilino para asignar
        inquilino = Inquilino.objects.first()
        
        superuser = CustomUser.objects.create(
            username='admin',
            email='admin@sistema.com',
            nombre_completo='Administrador del Sistema',
            rol='Administrador',
            id_inquilino=inquilino,
            password=make_password('admin123'),
            is_active=True,
            is_staff=True,
            is_superuser=True
        )
        
        print(f"✅ Superusuario creado:")
        print(f"   - Username: admin")
        print(f"   - Password: admin123")
        print(f"   - Email: admin@sistema.com")
        print(f"   ⚠️  CAMBIAR LA CONTRASEÑA INMEDIATAMENTE")

if __name__ == '__main__':
    try:
        create_sample_users()
        create_superuser_if_needed()
        print(f"\n🎉 Usuarios de ejemplo creados exitosamente!")
        
    except Exception as e:
        print(f"💥 Error durante la creación: {str(e)}")
        sys.exit(1)