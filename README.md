# Train Denver Connect

Train Denver Connect is a Django fitness training management project for Members, Coaches, and Administrators.

## Current setup

The project includes a responsive homepage, a shared template, static CSS, JavaScript and artwork, Django admin, SQLite configuration, registered application modules, and Django REST Framework configuration. The fitness workflows and API endpoints remain future development work. The module URL files are reserved for those routes.

## Run on Windows

Open PowerShell in the folder containing `manage.py`. If the included `venv` exists, run

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe manage.py migrate
.\venv\Scripts\python.exe manage.py runserver
```

If you do not have a virtual environment, create one first and use it for the same commands.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/ for the homepage or http://127.0.0.1:8000/login/ for account login. The Administration link appears after a staff user signs in. Django also protects http://127.0.0.1:8000/admin/ with staff authentication and permissions. Keep the server terminal open. To create an admin login, run `python manage.py createsuperuser` using the Python executable from your virtual environment.

## Verify the setup

```powershell
.\venv\Scripts\python.exe manage.py check
.\venv\Scripts\python.exe manage.py test core
```

## Project structure

- `TrainDenverConnect/` contains settings and the main URL configuration.
- `core/` serves the homepage.
- `accounts/`, `members/`, `coaches/`, `programs/`, `bookings/`, `training_sessions/`, `workouts/`, `attendance/`, `progress/`, and `dashboard/` are registered modules.
- `templates/` contains the shared layout and homepage.
- `static/` contains CSS, JavaScript, and images. Bootstrap CSS is loaded from a CDN and the local stylesheet provides the core layout.
- `media/` is for local uploads. Uploaded files, the local database, and virtual environments are excluded from Git.

## Week 1 discovery documents

- [Requirements](docs/requirements.md)
- [Development plan](docs/development_plan.md)
- [Sitemap](docs/sitemap.md)
- [Module list](docs/module_list.md)
- [Planning decisions](docs/planning_decisions.md)
- [Kickoff record](docs/kickoff_record.md)
- [Discovery status](docs/status.md)
- [Project setup status](docs/setup_status.md)
- [Setup test report](docs/testing_report.md)

## Configuration

The default settings are for local development. For deployment, set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=false`, and `DJANGO_ALLOWED_HOSTS` to appropriate values and configure production hosting and static/media storage. Never commit private keys or credentials.
