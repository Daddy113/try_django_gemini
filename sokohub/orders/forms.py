from django import forms
from .models import Order

class OrderCreateForm(forms.ModelForm):
    # Task 5.1: Checkout Form
    class Meta:
        model = Order
        fields = ['delivery_address', 'phone']
        labels = {
            'delivery_address': 'Delivery Address',
            'phone': 'Contact Phone Number'
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['delivery_address'].widget.attrs.update(
            {'class': 'form-control', 'rows': 3}
        )
        self.fields['phone'].widget.attrs.update(
            {'class': 'form-control'}
        )