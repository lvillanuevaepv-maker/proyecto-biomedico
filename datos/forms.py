
from django import forms
from .models import ConjuntoDatos


class ConjuntoDatosForm(forms.ModelForm):

    class Meta:
        model = ConjuntoDatos
        fields = [
            'nombre',
            'archivo',
        ]

        labels = {
            'nombre': 'Nombre del conjunto de datos',
            'archivo': 'Archivo CSV',
        }

        widgets = {
            'nombre': forms.TextInput(attrs={
                'placeholder': 'Introduce un nombre para el conjunto de datos'
            }),
        }

    def clean_archivo(self):
        archivo = self.cleaned_data.get('archivo')

        if archivo:
            if not archivo.name.lower().endswith('.csv'):
                raise forms.ValidationError(
                    'Solo se permiten archivos con extensión CSV.'
                )

        return archivo
