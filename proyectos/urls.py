
from django.urls import path
from . import views

app_name = 'proyectos'

urlpatterns = [
    path('', views.listar_proyectos, name='listar_proyectos'),
    path('crear/', views.crear_proyecto, name='crear_proyecto'),
    path('<int:proyecto_id>/', views.detalle_proyecto, name='detalle_proyecto'),
    path('<int:proyecto_id>/editar/', views.editar_proyecto, name='editar_proyecto'),
    path('<int:proyecto_id>/eliminar/', views.eliminar_proyecto, name='eliminar_proyecto'),
]
