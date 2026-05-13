from django.urls import path
from . import views

urlpatterns = [
    path('store/create/', views.create_store, name='create_store'),
    path('product/create/', views.create_product, name='create_product'),
    path('create-vendor-catalog/',views.create_vendor_catalog, name ='create_vendor_catalog'),
]