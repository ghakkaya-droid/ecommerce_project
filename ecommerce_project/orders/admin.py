from django.contrib import admin
from orders import models

# Register your models here.

admin.site.register(models.Order)
admin.site.register(models.Order_Item)