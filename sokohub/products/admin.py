from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Task 1.3: Admin list display
    list_display = ('name', 'vendor', 'price', 'stock', 'status')
    list_filter = ('status', 'vendor')
    search_fields = ('name', 'description')