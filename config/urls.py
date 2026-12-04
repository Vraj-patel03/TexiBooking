"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('drivers/', views.drivers_view, name='drivers'),
    path('drivers/<int:driver_id>/delete/', views.driver_delete, name='driver_delete'),
    path('drivers/<int:driver_id>/', views.driver_detail, name='driver_detail'),
    path('users/', views.users_view, name='users'),
    path('bookings/', views.bookings_view, name='bookings'),
    path('users/<int:user_id>/edit/', views.user_edit, name='user_edit'),
    path('users/<int:user_id>/delete/', views.user_delete, name='user_delete'),
    path('users/<int:user_id>/', views.user_detail, name='user_detail'),
    path('users/add/', views.user_create, name='user_create'),
    path('customer-register/', views.customer_register, name='customer_register'),
    path('customer-login/', views.customer_login, name='customer_login'),
    path('customer/dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('customer-logout/', views.customer_logout, name='customer_logout'),
    path('customer-forgot-password/',views.customer_forgot_password,name='customer_forgot_password'),
    path('customer-verify-otp/',views.customer_verify_otp,name='customer_verify_otp'),
    path('customer-reset-password/',views.customer_reset_password,name='customer_reset_password'),
    path('driver-register/',views.driver_register,name='driver_register'),
    path('driver-login/',views.driver_login,name='driver_login'),
    path('driver-dashboard/',views.driver_dashboard,name='driver_dashboard'),
    path('driver-logout/', views.driver_logout, name='driver_logout'),
    path('driver-forgot-password/',views.driver_forgot_password,name='driver_forgot_password'),
    path('driver-verify-otp/',views.driver_verify_otp,name='driver_verify_otp'),
    path('driver-reset-password/',views.driver_reset_password,name='driver_reset_password'),
    path('taxis/', views.taxis_view, name='taxis'),
    path('taxis/add/', views.taxi_create, name='taxi_create'),
    path('taxis/<int:taxi_id>/', views.taxi_detail, name='taxi_detail'),
    path('taxis/<int:taxi_id>/edit/', views.taxi_edit, name='taxi_edit'),
    path('taxis/<int:taxi_id>/delete/', views.taxi_delete, name='taxi_delete'),
]