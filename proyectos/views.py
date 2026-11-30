
from django.shortcuts import render, redirect, get_object_or_404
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


@login_required
def detalle_proyecto(request, proyecto_id):

    proyecto = get_object_or_404(
        Proyecto,
        id=proyecto_id,
        propietario=request.user
    )

    return render(request, 'proyectos/detalle_proyecto.html', {
        'proyecto': proyecto
    })


@login_required
def editar_proyecto(request, proyecto_id):

    proyecto = get_object_or_404(
        Proyecto,
        id=proyecto_id,
        propietario=request.user
    )

    if request.method == 'POST':
        form = ProyectoForm(request.POST, instance=proyecto)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'El proyecto se ha actualizado correctamente.'
            )

            return redirect(
                'proyectos:detalle_proyecto',
                proyecto_id=proyecto.id
            )

    else:
        form = ProyectoForm(instance=proyecto)

    return render(request, 'proyectos/editar_proyecto.html', {
        'form': form,
        'proyecto': proyecto
    })


@login_required
def eliminar_proyecto(request, proyecto_id):

    proyecto = get_object_or_404(
        Proyecto,
        id=proyecto_id,
        propietario=request.user
    )

    if request.method == 'POST':
        proyecto.delete()

        messages.success(
            request,
            'El proyecto se ha eliminado correctamente.'
        )

        return redirect('proyectos:listar_proyectos')

    return render(request, 'proyectos/confirmar_eliminacion.html', {
        'proyecto': proyecto
    })
