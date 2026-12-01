# NetPulse Django

An independent Django learning project for device inventory and monitoring. It uses Django ORM, its own SQLite database, Django Admin, server-rendered templates, and plain CSS. It does not import or connect to any other NetPulse project or database.

## Project and app

`netpulse_django/` is the project: it contains settings and the root URL configuration. `devices/` is the app: it owns the `Device` model, admin configuration, views, templates, and seed command. The root `manage.py` is Django's project command entry point.

## Setup

Python 3.12 or newer is recommended.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Set `DJANGO_SECRET_KEY` before running management commands; see the repository
README for a local development example.

Windows PowerShell activation:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Database and migrations

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py makemigrations --check --dry-run
python manage.py showmigrations devices
```

SQLite is created as `db.sqlite3` in this project folder and is excluded from version control.

## Django Admin

Create a personal admin account interactively; choose your own username and password when prompted:

```bash
python manage.py createsuperuser
```

Start the local development server (8085 is used for this lab):

```bash
python manage.py runserver 127.0.0.1:8085
```

Then visit [http://127.0.0.1:8085/admin/](http://127.0.0.1:8085/admin/) and sign in. The Device admin provides create, read, update, and delete actions, search, and type/status filters. Do not commit credentials. The generated Django secret key and development settings are not for production.

## Dashboard and inventory

- `/` — ORM-backed totals for devices, online/offline status, and distinct locations.
- `/devices/` — inventory table with GET search (`q`) across name, device ID, IP address, and location, plus device type and status filters.
- `/admin/` — Django Admin.

The Add device links reverse the Django Admin add URL. A GET filter only reads data and does not change records.

### MTV request flow

Browser request → URL pattern → view → `Device` model/ORM → SQLite → Django template → browser response.

### ORM examples

Run `python manage.py shell` and try:

```python
from devices.models import Device
Device.objects.all()
Device.objects.count()
Device.objects.filter(status="Online")
Device.objects.filter(device_type="Router")
Device.objects.filter(location="Chennai")
Device.objects.filter(device_name__icontains="server")
```

QuerySets describe database operations; Django translates filters and counts into SQL and returns model objects or scalar counts.

## Idempotent demonstration data

```bash
python manage.py seed_devices
python manage.py seed_devices
```

The command uses `get_or_create(device_id=..., defaults=...)`: it adds the 15 predefined records only when their IDs are absent, leaves existing records unchanged, and prints created/existing/current totals. On a new database it creates 5 routers, 5 switches, 5 servers; 11 online, 4 offline; across Chennai, Bengaluru, Hyderabad, Coimbatore, and Mumbai. The second run creates 0 records. Dashboard totals reflect all records already in the database, including records you add yourself.

## Tests and verification

```bash
python manage.py check
python manage.py test
```

Tests use Django's isolated test database; they do not add or delete records in the learner's normal database.

## Screenshot checklist

- Admin Devices page showing the device list and Add/Change controls.
- Dashboard showing 15 total, 11 online, 4 offline, and 5 locations on a fresh seeded database.
- Inventory search and status/type filters, plus the Add device page.
- First and second `seed_devices` output and passing test output.
