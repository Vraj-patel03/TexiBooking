
from django import forms
from .models import Taxi


class TaxiForm(forms.ModelForm):
    class Meta:
        model = Taxi
        fields = [
            'number',
            'type',
            'source',
            'destination',
            'price',
            'availability',
            'driver',
        ]

        widgets = {
            'number': forms.TextInput(attrs={'class': 'form-control'}),
            'type': forms.TextInput(attrs={'class': 'form-control'}),
            'source': forms.TextInput(attrs={'class': 'form-control'}),
            'destination': forms.TextInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'availability': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'driver': forms.Select(attrs={'class': 'form-select'}),
        }
