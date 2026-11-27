from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required

from .forms import RegistroUsuarioForm, InicioSesionForm


def registro(request):

    if request.user.is_authenticated:
        return redirect('usuarios:panel_principal')

    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            login(request, usuario)

            messages.success(
                request,
                'Tu cuenta se ha creado correctamente.'
            )

            return redirect('usuarios:panel_principal')

    else:
        form = RegistroUsuarioForm()

    return render(request, 'usuarios/registro.html', {
        'form': form
    })

class InicioSesionView(LoginView):
    template_name = 'usuarios/inicio_sesion.html'
    authentication_form = InicioSesionForm
    redirect_authenticated_user = True

@login_required
def panel_principal(request):
    return render(request, 'usuarios/panel_principal.html')