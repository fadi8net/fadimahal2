from django import forms
from .models import Installation
from django.core.exceptions import ValidationError
from decimal import Decimal

class InstallationForm(forms.ModelForm):
    class Meta:
        model = Installation
        fields = '__all__'
        widgets = {
            'installation_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        total_paid = cleaned_data.get('total_paid', Decimal('0'))
        total_purchase = cleaned_data.get('total_purchase_invoice', Decimal('0'))
        installation_cost = cleaned_data.get('installation_cost', Decimal('0'))

        if total_paid < (total_purchase + installation_cost):
            raise ValidationError(
                "إجمالي المدفوع يجب أن يكون أكبر من أو يساوي مجموع فاتورة الشراء وتكلفة التركيب"
            )
        return cleaned_data