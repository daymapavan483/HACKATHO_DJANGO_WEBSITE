from django.urls import path
from . import views

urlpatterns = [
    path('register', views.register_view, name='register'),
    path('verify/', views.verify_otp_view, name='verify_otp'),
    path('resend-otp/', views.resend_otp_view, name='resend_otp'),
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('reset-password/', views.reset_password_view, name='reset_password'),
    path('verify-reset-otp/', views.verify_reset_otp_view, name='verify_reset_otp'),
]
