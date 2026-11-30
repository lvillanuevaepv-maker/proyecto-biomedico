from django import forms
from .models import Proyecto


class ProyectoForm(forms.ModelForm):

    class Meta:
        model = Proyecto
        fields = [
            'nombre',
            'descripcion',
        ]

        labels = {
            'nombre': 'Nombre del proyecto',
            'descripcion': 'Descripción',
        }

        widgets = {
            'nombre': forms.TextInput(attrs={
                'placeholder': 'Introduce el nombre del proyecto'
            }),
            'descripcion': forms.Textarea(attrs={
                'placeholder': 'Describe brevemente el proyecto',
                'rows': 4,
            }),
        }