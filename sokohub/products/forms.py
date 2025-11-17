from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    # Task 3.2: Add Product Form
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'stock', 'image', 'status']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.ClearableFileInput):
                field.widget.attrs.update({'class': 'form-control-file'})
            else:
                field.widget.attrs.update({'class': 'form-control'})