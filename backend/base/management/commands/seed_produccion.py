from django.core.management.base import BaseCommand
from django.db import transaction
from base.models import Inmobiliaria, Cliente, Usuario
from produccion.models import OrdenProduccion
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Crea datos de prueba para el módulo de producción'

    @transaction.atomic
    def handle(self, *args, **kwargs):
        self.stdout.write('Creando datos de prueba...')
        
        # Crear inmobiliaria
        inmobiliaria = Inmobiliaria.objects.create(
            nombre='Inmobiliaria Ejemplo',
            ruc='20123456789',
            direccion='Av. Principal 123',
            telefono='987654321'
        )
        
        # Crear clientes
        cliente1 = Cliente.objects.create(
            nombre='Colegio San José',
            documento='20111222333',
            tipo='Colegio',
            telefono='999888777',
            email='info@sanjose.edu.pe',
            direccion='Av. Educación 456',
            id_inmobiliaria=inmobiliaria
        )
        
        cliente2 = Cliente.objects.create(
            nombre='María García',
            documento='45678912',
            tipo='Particular',
            telefono='987654321',
            email='maria@example.com',
            direccion='Jr. Las Flores 789',
            id_inmobiliaria=inmobiliaria
        )
        
        cliente3 = Cliente.objects.create(
            nombre='Empresa ABC S.A.C.',
            documento='20999888777',
            tipo='Empresa',
            telefono='999111222',
            email='contacto@abc.com.pe',
            direccion='Av. Industrial 567',
            id_inmobiliaria=inmobiliaria
        )
        
        cliente4 = Cliente.objects.create(
            nombre='José Martínez',
            documento='12345678',
            tipo='Particular',
            telefono='999222333',
            email='jose@example.com',
            direccion='Calle Los Pinos 123',
            id_inmobiliaria=inmobiliaria
        )
        
        cliente5 = Cliente.objects.create(
            nombre='I.E. María Auxiliadora',
            documento='20555666777',
            tipo='Colegio',
            telefono='999444555',
            email='contacto@mariaauxiliadora.edu.pe',
            direccion='Av. Educativa 789',
            id_inmobiliaria=inmobiliaria
        )
        
        cliente6 = Cliente.objects.create(
            nombre='Laura Vega',
            documento='87654321',
            tipo='Particular',
            telefono='999666777',
            email='laura@example.com',
            direccion='Jr. Los Olivos 456',
            id_inmobiliaria=inmobiliaria
        )
        
        # Crear usuarios
        operario1 = Usuario.objects.create(
            nombre_completo='Juan Pérez',
            email='juan@example.com',
            rol='Operario',
            id_inmobiliaria=inmobiliaria
        )
        
        operario2 = Usuario.objects.create(
            nombre_completo='Ana Martínez',
            email='ana@example.com',
            rol='Operario',
            id_inmobiliaria=inmobiliaria
        )
        
        operario3 = Usuario.objects.create(
            nombre_completo='Carlos López',
            email='carlos@example.com',
            rol='Operario',
            id_inmobiliaria=inmobiliaria
        )
        
        operario4 = Usuario.objects.create(
            nombre_completo='Miguel Torres',
            email='miguel@example.com',
            rol='Operario',
            id_inmobiliaria=inmobiliaria
        )
        
        # Crear órdenes de producción
        hoy = date.today()
        
        OrdenProduccion.objects.create(
            numero_op='OP-2024-001',
            pedido='PED-001',
            cliente=cliente1,
            descripcion='Fotos escolares promoción 2024',
            tipo='Graduación',
            estado='Pendiente',
            prioridad='Alta',
            operario=operario1,
            fecha_estimada=hoy + timedelta(days=45),
            id_inmobiliaria=inmobiliaria
        )
        
        OrdenProduccion.objects.create(
            numero_op='OP-2024-002',
            pedido='PED-002',
            cliente=cliente2,
            descripcion='Marco decorativo 30x40',
            tipo='Enmarcado',
            estado='En Proceso',
            prioridad='Media',
            operario=operario2,
            fecha_estimada=hoy + timedelta(days=40),
            id_inmobiliaria=inmobiliaria
        )
        
        OrdenProduccion.objects.create(
            numero_op='OP-2024-003',
            pedido='PED-003',
            cliente=cliente3,
            descripcion='Impresión de catálogos',
            tipo='Minilab',
            estado='Terminado',
            prioridad='Normal',
            operario=operario3,
            fecha_estimada=hoy + timedelta(days=35),
            id_inmobiliaria=inmobiliaria
        )
        
        OrdenProduccion.objects.create(
            numero_op='OP-2024-004',
            pedido='PED-004',
            cliente=cliente4,
            descripcion='Letras corporativas corte láser',
            tipo='Corte Láser',
            estado='Entregado',
            prioridad='Baja',
            operario=operario4,
            fecha_estimada=hoy + timedelta(days=31),
            id_inmobiliaria=inmobiliaria
        )
        
        OrdenProduccion.objects.create(
            numero_op='OP-2024-005',
            pedido='PED-005',
            cliente=cliente5,
            descripcion='Anuarios escolares',
            tipo='Graduación',
            estado='Pendiente',
            prioridad='Alta',
            operario=operario1,
            fecha_estimada=hoy + timedelta(days=50),
            id_inmobiliaria=inmobiliaria
        )
        
        OrdenProduccion.objects.create(
            numero_op='OP-2024-006',
            pedido='PED-006',
            cliente=cliente6,
            descripcion='Retoque fotográfico profesional',
            tipo='Edición Digital',
            estado='En Proceso',
            prioridad='Media',
            operario=operario2,
            fecha_estimada=hoy + timedelta(days=38),
            id_inmobiliaria=inmobiliaria
        )
        
        self.stdout.write(self.style.SUCCESS('Datos de prueba creados exitosamente'))