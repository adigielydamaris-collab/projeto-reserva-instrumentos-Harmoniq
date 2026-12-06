from django.urls import path
from django.contrib.auth import views as auth_views

from . import views

app_name = 'core'

urlpatterns = [
    path('', views.homeView, name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'),name='login'),
]