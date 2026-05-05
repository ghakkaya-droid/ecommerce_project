from django.urls import path
from . import views
from users.views import redirect_user


urlpatterns = [
    path('',redirect_user,name='home'),
]