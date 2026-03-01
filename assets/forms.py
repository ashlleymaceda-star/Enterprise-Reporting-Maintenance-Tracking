from django import forms
from .models import MaintenanceLog

class MaintenanceForm(forms.ModelForm):
    class Meta:
        model = MaintenanceLog
        fields = ['asset', 'service_date', 'description', 'cost']
        widgets = {
            'service_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'cost': forms.NumberInput(attrs={'class': 'form-control'}),
            'asset': forms.Select(attrs={'class': 'form-control'}),
        }