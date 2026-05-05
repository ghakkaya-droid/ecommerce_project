import openpyxl
from django.http import HttpResponse
from django.contrib import admin
from . import models
from django.contrib.auth.models import User

#UserProfile Excel download icin action fonksiyonu
def export_userprofiles_to_excel(modeladmin, request, queryset):
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "UserProfiles"

    # Header
    sheet.append(["Username", "User Type", "Phone", "Courier"])

    # Data
    for obj in queryset:
        sheet.append([
            obj.user.username,
            obj.user_type,
            obj.phone,
            obj.is_courier
        ])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response['Content-Disposition'] = 'attachment; filename=userprofiles.xlsx'

    workbook.save(response)
    return response

export_userprofiles_to_excel.short_description = "Export selected to Excel"

#UserProfile modeli için Admin Panelde özellik ve fonksiyon çalıştırma
class UserProfileAdmin(admin.ModelAdmin):
    
    list_display = ('user', 'user_type', 'phone', 'is_courier')
    actions = [export_userprofiles_to_excel]

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "user":
            used_users = models.UserProfile.objects.values_list('user_id', flat=True)
            queryset = User.objects.exclude(id__in=used_users)

            # 🔥 Eğer edit ekranındaysak mevcut user'ı ekle
            if request.resolver_match.kwargs.get('object_id'):
                obj_id = request.resolver_match.kwargs.get('object_id')
                current_profile = models.UserProfile.objects.get(id=obj_id)
                queryset = queryset | User.objects.filter(id=current_profile.user.id)

            kwargs["queryset"] = queryset

        return super().formfield_for_foreignkey(db_field, request, **kwargs)

#Vendor company request registration aplication

class CompanyRequestAdmin(admin.ModelAdmin):
    list_display = ('company_name','user','status','created_at' )
    list_filter = ['status']
    search_fields = ('company_name', 'tax_number')
    def save_model(self, request, obj, form, change):
        if change:
            old_obj = models.CompanyRequest.objects.get(pk=obj.pk)

            # 🔥 sadece pending → approved geçince çalış
            if old_obj.status != 'approved' and obj.status == 'approved':

                company = models.Company.objects.create(
                    name=obj.company_name,
                    tax_number=obj.tax_number,
                    address=obj.address
                )

                models.CompanyMembership.objects.create(
                    user=obj.user,
                    company=company,
                    role='owner'
                )

        super().save_model(request, obj, form, change)


# Register your models here.

admin.site.register(models.UserProfile,UserProfileAdmin)
admin.site.register(models.Company)
admin.site.register(models.CompanyMembership)
admin.site.register(models.ClientMembership)
admin.site.register(models.VendorApplication)
admin.site.register(models.CompanyRequest,CompanyRequestAdmin)