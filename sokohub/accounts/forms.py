from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class RegistrationForm(UserCreationForm):
    # Task 2.1: Registration form
    user_type = forms.ChoiceField(
        choices=CustomUser.USER_TYPE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="Register as"
    )
    phone = forms.CharField(max_length=20, required=True)
    location = forms.CharField(max_length=255, required=True, label="Location/Address")

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ('email', 'user_type', 'phone', 'location')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'].required = True
        
        # Add Bootstrap classes (crispy-forms handles this, but good practice)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({'class': 'form-control'})