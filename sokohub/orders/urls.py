from django.urls import path
from . import views

urlpatterns = [
    # Task 5.1
    path('checkout/<int:product_id>/', views.create_checkout, name='checkout'),
    
    # Task 5.2
    path('confirmation/<int:order_id>/', views.order_confirmation, name='order_confirmation'),
    
    # Task 5.3
    path('my-orders/', views.CustomerOrderHistoryView.as_view(), name='customer_order_history'),
    
    # Task 5.4
    path('manage/', views.VendorOrderListView.as_view(), name='vendor_order_list'),
]