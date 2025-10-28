from django.urls import path
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.views.generic import TemplateView
from django.urls import reverse_lazy
from .views import register_view, dashboard
from .forms import BootstrapAuthenticationForm


urlpatterns = [
    path('dashboard/', dashboard, name='dashboard'),
    path('register/', register_view, name='register'),

     # login and logout views using Django's built-in views
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html', authentication_form=BootstrapAuthenticationForm), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='registration/logout.html'), name='logout'),

    # home page - protected view
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('password-reset/', auth_views.PasswordResetView.as_view(
                            template_name='registration/password_reset_form.html',
                            email_template_name='registration/password_reset_email.html',
                            success_url=reverse_lazy('password_reset_done')
                        ), name='password_reset'),

     path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(
                            template_name='registration/password_reset_done.html'
                        ), name='password_reset_done'), 

     path('password-reset-confirm/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
                             template_name='registration/password_reset_confirm.html',
                             success_url=reverse_lazy('password_reset_complete')
                        ), name='password_reset_confirm'),
    
    path('password-reset-complete/', auth_views.PasswordResetCompleteView.as_view(
                                template_name='registration/password_reset_complete.html'),
                                name='password_reset_complete'),
     
]