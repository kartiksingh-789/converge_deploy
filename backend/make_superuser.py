import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()
try:
    admin = User.objects.get(username='admin')
    admin.is_staff = True
    admin.is_superuser = True
    admin.save()
    print("Successfully gave the 'admin' user Django superuser privileges.")
except Exception as e:
    print(f"Error: {e}")
