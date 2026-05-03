from django.urls import path
from . import views

urlpatterns = [
    path('signup/',views.signup,name='signup'),
    path('redirect/',views.redirect_user,name='redirect_user'),
    path('vendor/', views.vendor_dashboard, name='vendor_dashboard'),
    path('client/', views.client_dashboard, name='client_dashboard'),
]