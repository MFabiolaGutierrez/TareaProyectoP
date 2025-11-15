from django import forms
from .models import Cliente, Tienda, Compra

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nombre', 'email']


class TiendaForm(forms.ModelForm):
    class Meta:
        model = Tienda
        fields = ['nombre', 'direccion']

class CompraForm(forms.ModelForm):
    class Meta:
        model = Compra
        fields = ['cliente', 'tienda', 'fecha', 'monto']
