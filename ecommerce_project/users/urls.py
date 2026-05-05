from django.urls import path
from django.contrib.auth.views import LoginView
from . import views

urlpatterns = [
    path('signup/',views.signup,name='signup'),
    path('redirect/',views.redirect_user,name='redirect_user'),
    path('vendor/', views.vendor_dashboard, name='vendor_dashboard'),
    path('client/', views.client_dashboard, name='client_dashboard'),
    path('company-request/', views.company_request_create, name='company_request'),
    path('login/',LoginView.as_view(next_page='redirect_user'),name='login')
]