"""Create the first admin user from environment variables.

Set these on the server (never commit them):
    DJANGO_SUPERUSER_EMAIL
    DJANGO_SUPERUSER_PASSWORD
    DJANGO_SUPERUSER_USERNAME   (optional, default "admin")

If the email or password is missing, nothing is created.
"""
import os
import sys

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from accounts.models import CustomUser

email = os.environ.get('DJANGO_SUPERUSER_EMAIL', '').strip()
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', '')
username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin').strip() or 'admin'

if not email or not password:
    print('Skipping admin creation: set DJANGO_SUPERUSER_EMAIL and DJANGO_SUPERUSER_PASSWORD to create one.')
    sys.exit(0)

if len(password) < 12:
    print('Skipping admin creation: DJANGO_SUPERUSER_PASSWORD must be at least 12 characters.')
    sys.exit(0)

if CustomUser.objects.filter(email=email).exists():
    print('Admin user already exists.')
else:
    CustomUser.objects.create_superuser(username=username, email=email, password=password)
    print('Admin user created.')
