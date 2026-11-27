from django.conf import settings
from django.db import models


class Proyecto(models.Model):

    nombre = models.CharField(
        max_length=150,
        verbose_name='Nombre del proyecto'
    )

    descripcion = models.TextField(
        blank=True,
        verbose_name='Descripción'
    )

    propietario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='proyectos'
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha de creación'
    )

    def __str__(self):
        return self.nombre