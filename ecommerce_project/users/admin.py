from django.contrib import admin
from . import models

# Register your models here.

admin.site.register(models.UserProfile)
admin.site.register(models.Company)
admin.site.register(models.CompanyMembership)
admin.site.register(models.ClientMembership)
admin.site.register(models.VendorApplication)