from django.contrib import admin
from .models import Proyecto


@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):

    list_display = (
        'nombre',
        'propietario',
        'fecha_creacion',
    )

    list_filter = (
        'fecha_creacion',
    )

    search_fields = (
        'nombre',
        'propietario__email',
    )

    ordering = (
        '-fecha_creacion',
    )