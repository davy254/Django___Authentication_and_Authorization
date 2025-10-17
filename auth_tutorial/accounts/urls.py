from django.urls import path
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.views.generic import TemplateView
from .views import register_view
from .forms import BootstrapAuthenticationForm


urlpatterns = [
    path('register/', register_view, name='register'),

     # login and logout views using Django's built-in views
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html', authentication_form=BootstrapAuthenticationForm), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # home page - protected view
    path('', login_required(TemplateView.as_view(template_name='home.html')), name='home'),
]