from django.db.models import Q
from django.shortcuts import render
from .models import Device


def dashboard(request):
    devices = Device.objects.all()
    context = {
        'total_devices': devices.count(),
        'online_devices': devices.filter(status=Device.Status.ONLINE).count(),
        'offline_devices': devices.filter(status=Device.Status.OFFLINE).count(),
        'location_count': devices.values('location').distinct().count(),
    }
    return render(request, 'devices/dashboard.html', context)


def device_list(request):
    devices = Device.objects.all()
    search_query = request.GET.get('q', '').strip()
    device_type = request.GET.get('device_type', '')
    status = request.GET.get('status', '')

    if search_query:
        devices = devices.filter(
            Q(device_name__icontains=search_query)
            | Q(device_id__icontains=search_query)
            | Q(ip_address__icontains=search_query)
            | Q(location__icontains=search_query)
        )
    valid_types = {value for value, _label in Device.DeviceType.choices}
    valid_statuses = {value for value, _label in Device.Status.choices}
    if device_type in valid_types:
        devices = devices.filter(device_type=device_type)
    else:
        device_type = ''
    if status in valid_statuses:
        devices = devices.filter(status=status)
    else:
        status = ''

    return render(
        request,
        'devices/device_list.html',
        {
            'devices': devices,
            'search_query': search_query,
            'selected_type': device_type,
            'selected_status': status,
            'device_types': Device.DeviceType.choices,
            'statuses': Device.Status.choices,
        },
    )
