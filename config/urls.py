
"""
URL configuration for config project.
"""

from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', RedirectView.as_view(
        pattern_name='usuarios:panel_principal',
        permanent=False
    ), name='inicio'),

    path('admin/', admin.site.urls),
    path('usuarios/', include('usuarios.urls')),
    path('proyectos/', include('proyectos.urls')),
    path('datos/', include('datos.urls')),
]

# Servir archivos multimedia durante el desarrollo
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
