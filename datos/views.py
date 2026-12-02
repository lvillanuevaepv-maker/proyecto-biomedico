
import math
import pandas as pd

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from proyectos.models import Proyecto
from .models import ConjuntoDatos
from .forms import ConjuntoDatosForm
from .analisis import analizar_calidad


@login_required
def subir_conjunto_datos(request, proyecto_id):

    proyecto = get_object_or_404(
        Proyecto,
        id=proyecto_id,
        propietario=request.user
    )

    if request.method == 'POST':
        form = ConjuntoDatosForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            archivo = form.cleaned_data['archivo']

            try:
                # Leer el CSV sin modificar el archivo original
                df = pd.read_csv(archivo)

                # Comprobar que el archivo contiene filas de datos
                if df.empty:
                    raise ValueError(
                        'El archivo CSV no contiene filas de datos.'
                    )

                # Comprobar que tiene al menos dos columnas
                if len(df.columns) < 2:
                    raise ValueError(
                        'El archivo CSV debe contener al menos dos columnas.'
                    )

            except pd.errors.EmptyDataError:
                form.add_error(
                    'archivo',
                    'El archivo CSV está vacío.'
                )

            except pd.errors.ParserError:
                form.add_error(
                    'archivo',
                    'No se ha podido interpretar la estructura del archivo CSV.'
                )

            except UnicodeDecodeError:
                form.add_error(
                    'archivo',
                    'No se ha podido leer la codificación del archivo CSV.'
                )

            except ValueError as error:
                form.add_error('archivo', str(error))

            else:
                # Volver al principio del archivo antes de guardarlo
                archivo.seek(0)

                conjunto_datos = form.save(commit=False)
                conjunto_datos.proyecto = proyecto
                conjunto_datos.save()

                messages.success(
                    request,
                    'El conjunto de datos se ha subido correctamente.'
                )

                return redirect(
                    'proyectos:detalle_proyecto',
                    proyecto_id=proyecto.id
                )

    else:
        form = ConjuntoDatosForm()

    return render(request, 'datos/subir_conjunto_datos.html', {
        'form': form,
        'proyecto': proyecto
    })


@login_required
def detalle_conjunto_datos(request, conjunto_id):

    conjunto_datos = get_object_or_404(
        ConjuntoDatos,
        id=conjunto_id,
        proyecto__propietario=request.user
    )

    # Leer el CSV original guardado
    conjunto_datos.archivo.open('r')

    try:
        df = pd.read_csv(conjunto_datos.archivo)

        # Analizar la calidad del conjunto de datos
        resultado_calidad = analizar_calidad(df)

        # Obtener los nombres de las columnas
        columnas = df.columns.tolist()

        # Preparar una previsualización de las 10 primeras filas
        previsualizacion = df.head(10).to_dict(orient='records')

        # Seleccionar las columnas numéricas
        datos_numericos = df.select_dtypes(include='number').drop(columns=['id'], errors='ignore')

        # Preparar los datos para las visualizaciones
        datos_graficos = {}

        for columna in datos_numericos.columns:

            valores = datos_numericos[columna].dropna().tolist()

            # Convertir los valores a números compatibles con JSON
            datos_graficos[str(columna)] = [
                float(valor)
                for valor in valores
                if math.isfinite(float(valor))
            ]

    finally:
        conjunto_datos.archivo.close()

    return render(request, 'datos/detalle_conjunto_datos.html', {
        'conjunto_datos': conjunto_datos,
        'resultado_calidad': resultado_calidad,
        'columnas': columnas,
        'previsualizacion': previsualizacion,
        'datos_graficos': datos_graficos
    })
