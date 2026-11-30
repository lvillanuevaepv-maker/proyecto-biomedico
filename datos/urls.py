
from django.urls import path
from . import views

app_name = 'datos'

urlpatterns = [
    path(
        'proyecto/<int:proyecto_id>/subir/',
        views.subir_conjunto_datos,
        name='subir_conjunto_datos'
    ),

    path(
        'conjunto/<int:conjunto_id>/',
        views.detalle_conjunto_datos,
        name='detalle_conjunto_datos'
    ),
]
