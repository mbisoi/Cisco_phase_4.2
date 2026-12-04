from django.core.management.base import BaseCommand

from devices.models import Device


DEVICES = [
    ('RTR-CHN-001', 'Chennai Core Router', 'Router', '10.10.1.1', 'Online', 'Chennai'),
    ('RTR-BLR-001', 'Bengaluru Edge Router', 'Router', '10.10.2.1', 'Online', 'Bengaluru'),
    ('RTR-HYD-001', 'Hyderabad Branch Router', 'Router', '10.10.3.1', 'Offline', 'Hyderabad'),
    ('RTR-CBE-001', 'Coimbatore WAN Router', 'Router', '10.10.4.1', 'Online', 'Coimbatore'),
    ('RTR-MUM-001', 'Mumbai Gateway Router', 'Router', '10.10.5.1', 'Online', 'Mumbai'),
    ('SWT-CHN-001', 'Chennai Distribution Switch', 'Switch', '10.20.1.2', 'Online', 'Chennai'),
    ('SWT-BLR-001', 'Bengaluru Floor Switch', 'Switch', '10.20.2.2', 'Offline', 'Bengaluru'),
    ('SWT-HYD-001', 'Hyderabad Access Switch', 'Switch', '10.20.3.2', 'Online', 'Hyderabad'),
    ('SWT-CBE-001', 'Coimbatore Campus Switch', 'Switch', '10.20.4.2', 'Online', 'Coimbatore'),
    ('SWT-MUM-001', 'Mumbai Core Switch', 'Switch', '10.20.5.2', 'Online', 'Mumbai'),
    ('SRV-CHN-001', 'Chennai Monitoring Server', 'Server', '10.30.1.10', 'Online', 'Chennai'),
    ('SRV-BLR-001', 'Bengaluru Application Server', 'Server', '10.30.2.10', 'Offline', 'Bengaluru'),
    ('SRV-HYD-001', 'Hyderabad Database Server', 'Server', '10.30.3.10', 'Online', 'Hyderabad'),
    ('SRV-CBE-001', 'Coimbatore Backup Server', 'Server', '10.30.4.10', 'Offline', 'Coimbatore'),
    ('SRV-MUM-001', 'Mumbai Log Server', 'Server', '10.30.5.10', 'Online', 'Mumbai'),
]


class Command(BaseCommand):
    help = 'Create the predefined NetPulse devices without changing existing records.'

    def handle(self, *args, **options):
        created_count = 0
        existing_count = 0
        for device_id, device_name, device_type, ip_address, status, location in DEVICES:
            _device, created = Device.objects.get_or_create(
                device_id=device_id,
                defaults={
                    'device_name': device_name,
                    'device_type': device_type,
                    'ip_address': ip_address,
                    'status': status,
                    'location': location,
                },
            )
            if created:
                created_count += 1
            else:
                existing_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Seed complete: {created_count} created, {existing_count} already existed, '
                f'{Device.objects.count()} devices currently in database.'
            )
        )
