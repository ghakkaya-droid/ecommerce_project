from django.contrib import admin
from products import models


# 🔷 PRODUCT ADMIN

class ProductAdmin(admin.ModelAdmin):

    def formfield_for_foreignkey(self, db_field, request, **kwargs):

        if db_field.name == "catalog":

            kwargs["queryset"] = models.Catalog.objects.filter(
                parent__isnull=False
            )

        return super().formfield_for_foreignkey(
            db_field,
            request,
            **kwargs
        )


# 🔷 GLOBAL CATALOG ADMIN

class CatalogAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "parent",
    )

    def formfield_for_foreignkey(self, db_field, request, **kwargs):

        # 🔷 sadece root kategoriler parent olabilir

        if db_field.name == "parent":

            kwargs["queryset"] = models.Catalog.objects.filter(
                parent__isnull=True
            )

        return super().formfield_for_foreignkey(
            db_field,
            request,
            **kwargs
        )


# 🔷 VENDOR CATALOG ADMIN

class VendorCatalogAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "user",
        "parent",
        "global_catalog",
        "created_at",
    )

    search_fields = (
        "name",
        "user__username",
    )

    list_filter = (
        "global_catalog",
    )

    def formfield_for_foreignkey(self, db_field, request, **kwargs):

        # 🔷 sadece global root category seçilebilir

        if db_field.name == "global_catalog":

            kwargs["queryset"] = models.Catalog.objects.filter(
                parent__isnull=True
            )

        return super().formfield_for_foreignkey(
            db_field,
            request,
            **kwargs
        )


admin.site.register(models.Store)
admin.site.register(models.Catalog, CatalogAdmin)
admin.site.register(models.Product, ProductAdmin)
admin.site.register(models.VendorCatalog, VendorCatalogAdmin)