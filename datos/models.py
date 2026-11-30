
from django.db import models
from proyectos.models import Proyecto


class ConjuntoDatos(models.Model):

    proyecto = models.ForeignKey(
        Proyecto,
        on_delete=models.CASCADE,
        related_name='conjuntos_datos',
        verbose_name='Proyecto'
    )

    nombre = models.CharField(
        max_length=150,
        verbose_name='Nombre del conjunto de datos'
    )

    archivo = models.FileField(
        upload_to='conjuntos_datos/',
        verbose_name='Archivo original'
    )

    fecha_subida = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha de subida'
    )

    class Meta:
        verbose_name = 'conjunto de datos'
        verbose_name_plural = 'conjuntos de datos'

    def __str__(self):
        return self.nombre
