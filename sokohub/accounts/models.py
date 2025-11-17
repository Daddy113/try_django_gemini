from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # Task 1.2: Custom User model
    USER_TYPE_CHOICES = (
        ('vendor', 'Vendor'),
        ('customer', 'Customer'),
    )
    
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='customer')
    phone = models.CharField(max_length=20, blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.username
    
    # Properties for easy access in templates (Task 2.4)
    @property
    def is_vendor(self):
        return self.user_type == 'vendor'

    @property
    def is_customer(self):
        return self.user_type == 'customer'