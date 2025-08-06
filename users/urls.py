# # users/urls.py
# from django.urls import path
# from . import views

# urlpatterns = [
#     path('register/', views.register, name='register'),
# ]
from django.urls import path
from django.http import HttpResponse
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('success/', lambda request: HttpResponse("Registration Successful!"), name='success'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
]
