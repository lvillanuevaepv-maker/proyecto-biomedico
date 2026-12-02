
import pandas as pd


def analizar_estructura(df):
    return {
        'numero_filas': int(df.shape[0]),
        'numero_columnas': int(df.shape[1]),
        'columnas': list(df.columns),
        'tipos_datos': {
            columna: str(tipo)
            for columna, tipo in df.dtypes.items()
        }
    }


def analizar_valores_ausentes(df):
    valores_ausentes = df.isnull().sum()
    porcentajes = (df.isnull().mean() * 100).round(2)

    return {
        'total_valores_ausentes': int(valores_ausentes.sum()),
        'por_columna': {
            columna: {
                'cantidad': int(valores_ausentes[columna]),
                'porcentaje': float(porcentajes[columna])
            }
            for columna in df.columns
        }
    }


def analizar_duplicados(df):
    numero_duplicados = int(df.duplicated().sum())

    return {
        'numero_filas_duplicadas': numero_duplicados
    }


def analizar_estadisticas_descriptivas(df):
    # Seleccionar únicamente las columnas numéricas
    columnas_numericas = df.select_dtypes(include='number')

    estadisticas = {}

    for columna in columnas_numericas.columns:

        datos = columnas_numericas[columna]

        desviacion = datos.std()

        estadisticas[columna] = {
            'media': round(float(datos.mean()), 2),
            'mediana': round(float(datos.median()), 2),
            'desviacion_estandar': (
                round(float(desviacion), 2)
                if pd.notna(desviacion)
                else None
            ),
            'minimo': round(float(datos.min()), 2),
            'maximo': round(float(datos.max()), 2)
        }

    return estadisticas


def analizar_calidad(df):
    resultado = {
        'estructura': analizar_estructura(df),
        'valores_ausentes': analizar_valores_ausentes(df),
        'duplicados': analizar_duplicados(df),
        'estadisticas_descriptivas': analizar_estadisticas_descriptivas(df)
    }

    return resultado
