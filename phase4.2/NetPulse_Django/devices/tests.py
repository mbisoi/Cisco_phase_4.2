from io import StringIO

from django.contrib import admin
from django.db import IntegrityError, transaction
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import Device


def make_device(device_id='NP-001', **overrides):
    values = {
        'device_name': 'Chennai Core Router',
        'device_type': Device.DeviceType.ROUTER,
        'ip_address': '10.0.0.1',
        'status': Device.Status.ONLINE,
        'location': 'Chennai',
    }
    values.update(overrides)
    return Device.objects.create(device_id=device_id, **values)


class DeviceModelAdminTests(TestCase):
    def test_status_defaults_to_online_and_string_is_readable(self):
        device = Device.objects.create(
            device_id='NP-001',
            device_name='Core Router',
            device_type=Device.DeviceType.ROUTER,
            ip_address='10.0.0.1',
            location='Chennai',
        )
        self.assertEqual(device.status, Device.Status.ONLINE)
        self.assertEqual(str(device), 'NP-001 - Core Router')

    def test_device_id_must_be_unique(self):
        make_device()
        with self.assertRaises(IntegrityError), transaction.atomic():
            make_device(device_name='Duplicate')

    def test_device_is_registered_with_expected_admin_configuration(self):
        self.assertTrue(admin.site.is_registered(Device))
        model_admin = admin.site._registry[Device]
        self.assertEqual(model_admin.list_display[0], 'device_id')
        self.assertIn('device_type', model_admin.list_filter)
        self.assertIn('device_id', model_admin.search_fields)


class DashboardInventoryTests(TestCase):
    def test_dashboard_counts_devices_statuses_and_distinct_locations(self):
        make_device('NP-001')
        make_device(
            'NP-002',
            device_type=Device.DeviceType.SERVER,
            status=Device.Status.OFFLINE,
            location='Bengaluru',
        )
        make_device('NP-003', location='Chennai')

        response = self.client.get(reverse('dashboard'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['total_devices'], 3)
        self.assertEqual(response.context['online_devices'], 2)
        self.assertEqual(response.context['offline_devices'], 1)
        self.assertEqual(response.context['location_count'], 2)

    def test_inventory_lists_devices_and_empty_state(self):
        response = self.client.get(reverse('device_list'))
        self.assertContains(response, 'No devices match these filters')
        self.assertContains(response, 'Add device')
        self.assertContains(response, reverse('admin:devices_device_add'))

        make_device()
        response = self.client.get(reverse('device_list'))
        self.assertContains(response, 'Chennai Core Router')
        self.assertContains(response, '10.0.0.1')

    def test_search_matches_name_id_ip_or_location(self):
        make_device('RTR-CHN-009', device_name='Core Gateway')
        make_device(
            'SRV-BLR-001',
            device_name='Metrics Host',
            device_type=Device.DeviceType.SERVER,
            ip_address='10.0.0.9',
            location='Bengaluru',
        )

        for term in ('Gateway', 'RTR-CHN', '10.0.0.9', 'Bengaluru'):
            with self.subTest(term=term):
                response = self.client.get(reverse('device_list'), {'q': term})
                self.assertEqual(response.status_code, 200)
                self.assertEqual(len(response.context['devices']), 1)

    def test_type_and_status_filters_can_be_combined_and_invalid_values_ignored(self):
        make_device('RTR-001')
        make_device(
            'SRV-001',
            device_type=Device.DeviceType.SERVER,
            status=Device.Status.OFFLINE,
        )
        make_device(
            'SRV-002',
            device_type=Device.DeviceType.SERVER,
            status=Device.Status.ONLINE,
        )

        response = self.client.get(
            reverse('device_list'),
            {'device_type': 'Server', 'status': 'Offline'},
        )
        self.assertEqual(
            [device.device_id for device in response.context['devices']],
            ['SRV-001'],
        )
        response = self.client.get(
            reverse('device_list'),
            {'device_type': 'Unknown', 'status': 'Invalid'},
        )
        self.assertEqual(len(response.context['devices']), 3)


class SeedDevicesCommandTests(TestCase):
    def run_seed(self):
        output = StringIO()
        call_command('seed_devices', stdout=output)
        return output.getvalue()

    def test_seed_creates_expected_devices_and_is_idempotent(self):
        first_output = self.run_seed()
        self.assertEqual(Device.objects.count(), 15)
        self.assertEqual(Device.objects.filter(device_type='Router').count(), 5)
        self.assertEqual(Device.objects.filter(device_type='Switch').count(), 5)
        self.assertEqual(Device.objects.filter(device_type='Server').count(), 5)
        self.assertEqual(Device.objects.filter(status='Online').count(), 11)
        self.assertEqual(Device.objects.filter(status='Offline').count(), 4)
        self.assertEqual(Device.objects.values('location').distinct().count(), 5)
        self.assertIn('15 created, 0 already existed', first_output)

        second_output = self.run_seed()
        self.assertEqual(Device.objects.count(), 15)
        self.assertIn('0 created, 15 already existed', second_output)

    def test_seed_preserves_existing_learner_record_with_matching_id(self):
        existing = make_device(
            'RTR-CHN-001',
            device_name='Learner-owned Router',
            status=Device.Status.OFFLINE,
        )

        self.run_seed()

        existing.refresh_from_db()
        self.assertEqual(existing.device_name, 'Learner-owned Router')
        self.assertEqual(existing.status, Device.Status.OFFLINE)
        self.assertEqual(Device.objects.count(), 15)
