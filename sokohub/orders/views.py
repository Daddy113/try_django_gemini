from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib import messages
from django.db import transaction
from .models import Order, OrderItem
from products.models import Product
from .forms import OrderCreateForm
from accounts.decorators import customer_required, vendor_required

# Task 5.1: Simple Checkout
@login_required
@customer_required
@transaction.atomic # Ensures database consistency
def create_checkout(request, product_id):
    product = get_object_or_404(Product, id=product_id, status='active')
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        quantity = int(request.POST.get('quantity', 1))

        if product.stock < quantity:
            messages.error(request, "Not enough stock available.")
            return redirect('product_detail', pk=product.id)
        
        if form.is_valid():
            # Create Order
            order = form.save(commit=False)
            order.customer = request.user
            order.total = product.price * quantity
            order.save()
            
            # Create OrderItem
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price
            )
            
            # Decrement stock
            product.stock -= quantity
            product.save()
            
            messages.success(request, "Order placed successfully!")
            # Task 5.2: Redirect to confirmation
            return redirect('order_confirmation', order_id=order.id)
    
    else:
        # Pre-fill form from user profile
        initial_data = {
            'delivery_address': request.user.location,
            'phone': request.user.phone
        }
        form = OrderCreateForm(initial=initial_data)
        
        # Quantity from product detail page
        quantity = int(request.GET.get('quantity', 1))
        
        if product.stock < quantity:
            messages.warning(request, "Requested quantity not available, set to max.")
            quantity = product.stock
        
        if quantity == 0:
            messages.error(request, "This product is out of stock.")
            return redirect('product_detail', pk=product.id)
            
        total = product.price * quantity

        context = {
            'form': form,
            'product': product,
            'quantity': quantity,
            'total': total
        }
        return render(request, 'orders/checkout.html', context)

# Task 5.2: Order Confirmation
@login_required
@customer_required
def order_confirmation(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    return render(request, 'orders/order_confirmation.html', {'order': order})

# Task 5.3: Customer Order History
@method_decorator([login_required, customer_required], name='dispatch')
class CustomerOrderHistoryView(ListView):
    model = Order
    template_name = 'orders/customer_order_history.html'
    context_object_name = 'orders'
    paginate_by = 10

    def get_queryset(self):
        return Order.objects.filter(customer=self.request.user).order_by('-created_at')

# Task 5.4: Vendor Order Management
@method_decorator([login_required, vendor_required], name='dispatch')
class VendorOrderListView(ListView):
    model = OrderItem
    template_name = 'orders/vendor_order_list.html'
    context_object_name = 'order_items'
    paginate_by = 20

    def get_queryset(self):
        # Get all OrderItems that contain products sold by this vendor
        return OrderItem.objects.filter(product__vendor=self.request.user).order_by('-order__created_at')