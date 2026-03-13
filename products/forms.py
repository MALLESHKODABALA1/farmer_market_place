from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['crop_type', 'quantity', 'price', 'harvest_date', 'description']