from django.contrib import admin
from products import models

# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "catalog":
            kwargs["queryset"] = models.Catalog.objects.filter(parent__isnull=False)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
    
class CatalogAdmin(admin.ModelAdmin):
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "parent":
            kwargs["queryset"] = models.Catalog.objects.filter(parent__isnull=False)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)    

admin.site.register(models.Store)
admin.site.register(models.Catalog,CatalogAdmin)
admin.site.register(models.Product,ProductAdmin)