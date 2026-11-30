# PHYTON Platform

Django-based SMM workspace MVP.

## Local setup
1. Create and activate a Python virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and set a strong `SECRET_KEY`, `DEBUG=True`, and `ALLOWED_HOSTS=127.0.0.1,localhost`.
4. Run migrations: `python manage.py migrate`
5. Create an admin user: `python manage.py createsuperuser`
6. Start server: `python manage.py runserver`

Templates are stored under `templates/core/`. API endpoints are under `/api/`.

## Current limitations
Social account records are placeholders; Meta/TikTok OAuth is not implemented. Subscription invoices are created as pending; no payment provider or verified webhook is connected. Analytics use manually stored campaign metrics. Team invitations and member permissions are not implemented. Review production security settings, email delivery, backups, and deployment configuration before launch.
