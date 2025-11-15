from django import forms

class ClienteForm(forms.Form):
    nombre = forms.CharField(label="nombre", required=True)
    correo = forms.EmailField(label="correo", required=True)
    anio_nacimiento =forms.IntegerField(label="anio_nacimiento", required=True)
