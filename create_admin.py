#!/usr/bin/env python
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_config.settings')
django.setup()

from django.contrib.auth.models import User

# Delete existing superuser if it exists
User.objects.filter(username='admin').delete()

# Create new superuser
User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
print("Superuser created successfully!")
print("Username: admin")
print("Password: admin123")
print("Email: admin@example.com")
