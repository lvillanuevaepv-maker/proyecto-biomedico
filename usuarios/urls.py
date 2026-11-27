from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

app_name = 'usuarios'

urlpatterns = [
    path('registro/', views.registro, name='registro'),
    path('inicio-sesion/', views.InicioSesionView.as_view(), name='inicio_sesion'),
    path('panel/', views.panel_principal, name='panel_principal'),
    path('cerrar-sesion/', LogoutView.as_view(), name='cerrar_sesion'),
]