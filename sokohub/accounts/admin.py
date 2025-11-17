from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    # Task 1.3: Admin list display
    list_display = ('username', 'email', 'user_type', 'is_staff')
    
    # Add custom fields to admin edit/create forms
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('user_type', 'phone', 'location')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('user_type', 'phone', 'location')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
