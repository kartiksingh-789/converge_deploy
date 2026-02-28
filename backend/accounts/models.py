from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('member', 'Member'),
    )
    
    email = models.EmailField(unique=True)
    avatar = models.URLField(blank=True, null=True, help_text="URL to avatar image")
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='member')
    is_online = models.BooleanField(default=False)
    
    # Optionally override groups and user_permissions to avoid related_name clashes
    # if you ever use this with other auth mechanisms, though AbstractUser handles it mostly.
    
    def __str__(self):
        return self.username
