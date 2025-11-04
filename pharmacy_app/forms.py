from django import forms
from .models import Medicine, Employee, Sale


class UserLoginForm(forms.Form):
    """Form for user login"""
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username',
            'required': True
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password',
            'required': True
        })
    )


class MedicineForm(forms.ModelForm):
    """Form for adding/updating medicine"""
    class Meta:
        model = Medicine
        fields = ['name', 'price', 'quantity', 'uses', 'company_name', 'mfg_date', 'expiry_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Medicine Name'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Price', 'step': '0.01'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Quantity'}),
            'uses': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Uses', 'rows': 3}),
            'company_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Company Name'}),
            'mfg_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'expiry_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        labels = {
            'name': 'Medicine Name',
            'price': 'Price (Rs.)',
            'quantity': 'Quantity',
            'uses': 'Uses',
            'company_name': 'Company Name',
            'mfg_date': 'Manufacturing Date',
            'expiry_date': 'Expiry Date',
        }


class SaleForm(forms.ModelForm):
    """Form for recording sales"""
    class Meta:
        model = Sale
        fields = ['medicine', 'quantity']
        widgets = {
            'medicine': forms.Select(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Quantity', 'min': '1'}),
        }
        labels = {
            'medicine': 'Medicine',
            'quantity': 'Quantity',
        }


class EmployeeForm(forms.Form):
    """Form for adding employees"""
    name = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Full Name',
            'required': True
        }),
        label='Employee Name'
    )
    cnic = forms.CharField(
        max_length=13,
        min_length=13,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '1234567890123',
            'required': True,
            'pattern': '[0-9]{13}'
        }),
        label='CNIC (13 digits)'
    )
    contact = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+923001234567',
            'required': True
        }),
        label='Contact Number'
    )
