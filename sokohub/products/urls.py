from django.urls import path
from .views import (
    vendor_dashboard, VendorProductListView, ProductCreateView,
    ProductListView, ProductDetailView
)

urlpatterns = [
    # Customer URLs
    path('', ProductListView.as_view(), name='product_list'),
    path('<int:pk>/', ProductDetailView.as_view(), name='product_detail'),

    # Vendor URLs
    path('dashboard/', vendor_dashboard, name='vendor_dashboard'),
    path('my-products/', VendorProductListView.as_view(), name='vendor_product_list'),
    path('add/', ProductCreateView.as_view(), name='product_add'),
]