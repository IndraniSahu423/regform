# users/views.py
from django.shortcuts import render, redirect
from .forms import RegistrationForm
from .models import Registration

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            print("Form is valid and data is being saved")
            Registration.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone'],
                password=form.cleaned_data['password'],  # save only one password
            )
            form.save()
            return redirect('login')  # ya koi bhi valid URL
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form})



