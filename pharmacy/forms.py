from django import forms
from .models import Medicine

class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = ['name', 'batch_number', 'expiry_date', 'stock_quantity', 'price']
        widgets = {
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
        }