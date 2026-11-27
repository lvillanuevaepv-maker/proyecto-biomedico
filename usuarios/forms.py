from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario


class RegistroUsuarioForm(UserCreationForm):

    class Meta:
        model = Usuario
        fields = ['email', 'first_name', 'last_name']

        labels = {
            'email': 'Correo electrónico',
            'first_name': 'Nombre',
            'last_name': 'Apellidos',
        }

        widgets = {
            'email': forms.EmailInput(attrs={
                'placeholder': 'Introduce tu correo electrónico'
            }),
            'first_name': forms.TextInput(attrs={
                'placeholder': 'Introduce tu nombre'
            }),
            'last_name': forms.TextInput(attrs={
                'placeholder': 'Introduce tus apellidos'
            }),
        }

from django.contrib.auth.forms import AuthenticationForm


class InicioSesionForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].label = 'Correo electrónico'

        self.fields['username'].widget.attrs.update({
            'placeholder': 'Introduce tu correo electrónico'
        })

        self.fields['password'].label = 'Contraseña'

        self.fields['password'].widget.attrs.update({
            'placeholder': 'Introduce tu contraseña'
        })