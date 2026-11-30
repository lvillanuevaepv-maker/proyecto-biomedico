
from django.contrib import admin
from .models import ConjuntoDatos


@admin.register(ConjuntoDatos)
class ConjuntoDatosAdmin(admin.ModelAdmin):

    list_display = (
        'nombre',
        'proyecto',
        'fecha_subida',
    )

    list_filter = (
        'fecha_subida',
        'proyecto',
    )

    search_fields = (
        'nombre',
        'proyecto__nombre',
    )

    ordering = (
        '-fecha_subida',
    )
