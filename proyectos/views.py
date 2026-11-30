
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Proyecto
from .forms import ProyectoForm


@login_required
def listar_proyectos(request):

    proyectos = Proyecto.objects.filter(
        propietario=request.user
    ).order_by('-fecha_creacion')

    return render(request, 'proyectos/listar_proyectos.html', {
        'proyectos': proyectos
    })


@login_required
def crear_proyecto(request):

    if request.method == 'POST':
        form = ProyectoForm(request.POST)

        if form.is_valid():
            proyecto = form.save(commit=False)
            proyecto.propietario = request.user
            proyecto.save()

            messages.success(
                request,
                'El proyecto se ha creado correctamente.'
            )

            return redirect('proyectos:listar_proyectos')

    else:
        form = ProyectoForm()

    return render(request, 'proyectos/crear_proyecto.html', {
        'form': form
    })
