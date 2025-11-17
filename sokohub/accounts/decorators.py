from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import redirect
from django.contrib import messages

# Task 2.3: Access Control Decorators
def vendor_required(function):
    def wrap(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.is_vendor:
            return function(request, *args, **kwargs)
        else:
            messages.error(request, "Access denied. Vendor account required.")
            return redirect('homepage')
    return wrap

def customer_required(function):
    def wrap(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.is_customer:
            return function(request, *args, **kwargs)
        else:
            messages.error(request, "Access denied. Customer account required.")
            return redirect('homepage')
    return wrap