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


def analizar_calidad(df):

    resultado = {
        'estructura': analizar_estructura(df),
        'valores_ausentes': analizar_valores_ausentes(df),
        'duplicados': analizar_duplicados(df)
    }

    return resultado
