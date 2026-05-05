from django.core.exceptions import ValidationError
from django import forms
from .models import CompanyRequest
from .models import Company


class CompanyRequestForm(forms.ModelForm):
    class Meta:
        model = CompanyRequest
        fields = ['company_name', 'tax_number', 'address']

        widgets = {
            'company_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'tax_number': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'address': forms.Textarea(attrs={
                'rows': 2,
                'class': 'form-control'
            })
        }

    def clean_company_name(self):
        name = self.cleaned_data['company_name']
        if Company.objects.filter(name=name).exists():
            raise ValidationError("Bu isimde bir şirket zaten mevcut.")
        return name
