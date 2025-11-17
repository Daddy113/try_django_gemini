from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.contrib import messages
from .forms import RegistrationForm

# Task 2.1: User Registration
def register_view(request):
    if request.user.is_authenticated:
        return redirect('homepage')

    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Auto-login
            messages.success(request, "Registration successful!")
            
            # Task 2.1: Redirect based on user_type
            if user.is_vendor:
                return redirect('vendor_dashboard')
            else:
                return redirect('product_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = RegistrationForm()
    
    return render(request, 'registration/register.html', {'form': form})

# Task 2.2: Login
class CustomLoginView(LoginView):
    template_name = 'registration/login.html'
    
    def get_success_url(self):
        # Task 2.2: Redirect based on user_type
        user = self.request.user
        if user.is_vendor:
            return redirect('vendor_dashboard').url
        else:
            return redirect('product_list').url

# Task 2.2: Logout
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('homepage')