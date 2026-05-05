from django import forms
from .models import Product,Store

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "name",
            "description",
            "price",
            "stock",
            "catalog",
            "image",
            "gender",
            "age_group",
        ]

class StoreForm(forms.ModelForm):

    class Meta:
        model = Store
        fields = ['name', 'description', 'logo']  # company hariç

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        self.company_id = kwargs.pop('company_id', None)
        super().__init__(*args, **kwargs)

    def clean_name(self):
        name = self.cleaned_data.get("name")

        if self.user and self.company_id:
            try:
                company_id = int(self.company_id)
            except (TypeError, ValueError):
                return name  # invalid id gelirse patlamasın

            qs = Store.objects.filter(
                company_id=company_id,
                name__iexact=name
            )

            # 🔥 UPDATE DURUMU → kendini hariç tut
            if self.instance and self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)

            if qs.exists():
                raise forms.ValidationError("Bu isimde mağaza zaten var.")

        return name