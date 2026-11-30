from django.urls import path
from . import views

app_name = 'proyectos'

urlpatterns = [
    path('', views.listar_proyectos, name='listar_proyectos'),
    path('crear/', views.crear_proyecto, name='crear_proyecto'),
]