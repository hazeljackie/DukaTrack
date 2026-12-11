from django import forms
from .models import Product, Sale, Expense, Restock

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'name_sw', 'buying_price', 'selling_price', 'quantity', 'low_stock_level']
        labels = {'name_sw': 'Swahili name (optional)', 'low_stock_level': 'Warn me when stock reaches'}

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ['product', 'quantity']

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['category', 'description', 'amount', 'date']
        widgets = {'date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d')}

class RestockForm(forms.ModelForm):
    class Meta:
        model = Restock
        fields = ['product', 'quantity', 'unit_cost']
        labels = {'unit_cost': 'Buying price each (leave blank to keep current)'}