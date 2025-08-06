# users/forms.py
from django import forms
from .models import Registration
#from .models import CustomUser

class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Registration
        fields = ['name', 'email', 'phone', 'password']
