from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, DetailView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Product
from orders.models import OrderItem
from .forms import ProductForm
from accounts.decorators import vendor_required

# --- Customer-Facing Views ---

# Task 4.1: Homepage
def homepage(request):
    # Show 8 newest active products
    newest_products = Product.objects.filter(status='active').order_by('-created_at')[:8]
    context = {
        'products': newest_products
    }
    return render(request, 'homepage.html', context)

# Task 4.2: Product Listing Page
class ProductListView(ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        # Show all active products
        queryset = Product.objects.filter(status='active')
        
        # Task 4.2: Basic Sorting
        sort = self.request.GET.get('sort')
        if sort == 'price_low':
            queryset = queryset.order_by('price')
        elif sort == 'price_high':
            queryset = queryset.order_by('-price')
        else:
            queryset = queryset.order_by('-created_at') # Default: newest
            
        return queryset

# Task 4.3: Product Detail Page
class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.object.stock > 0:
            # Create quantity choices (1 to min(10, stock))
            context['quantity_range'] = range(1, min(self.object.stock, 10) + 1)
        return context


# --- Vendor-Facing Views ---

# Task 3.1: Vendor Dashboard
@login_required
@vendor_required
def vendor_dashboard(request):
    vendor = request.user
    products = Product.objects.filter(vendor=vendor)
    
    total_products = products.count()
    active_products = products.filter(status='active').count()
    out_of_stock = products.filter(stock=0).count()
    
    # Get order items for this vendor's products
    vendor_order_items = OrderItem.objects.filter(product__vendor=vendor)
    pending_orders_count = vendor_order_items.filter(order__status='pending').distinct('order').count()
    
    recent_products = products.order_by('-created_at')[:5]

    context = {
        'total_products': total_products,
        'active_products': active_products,
        'out_of_stock': out_of_stock,
        'pending_orders_count': pending_orders_count,
        'recent_products': recent_products,
    }
    return render(request, 'products/vendor_dashboard.html', context)

# Task 3.2: Add Product
@method_decorator([login_required, vendor_required], name='dispatch')
class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'products/product_form.html'
    success_url = reverse_lazy('vendor_product_list')

    def form_valid(self, form):
        form.instance.vendor = self.request.user # Assign vendor
        messages.success(self.request, "Product added successfully!")
        return super().form_valid(form)

# Task 3.3: Product List (Vendor View)
@method_decorator([login_required, vendor_required], name='dispatch')
class VendorProductListView(ListView):
    model = Product
    template_name = 'products/vendor_product_list.html'
    context_object_name = 'products'
    paginate_by = 10 

    def get_queryset(self):
        # Show only products belonging to the logged-in vendor
        return Product.objects.filter(vendor=self.request.user).order_by('-created_at')