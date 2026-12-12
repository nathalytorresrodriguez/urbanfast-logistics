
import pandas as pd
import numpy as np
from scipy.stats import pearsonr
import joblib


def cargar_datos(ruta):
    """Carga un archivo Excel."""
    return pd.read_excel(ruta)


def calcular_correlacion(variable_x, variable_y):
    """Calcula el coeficiente de correlación de Pearson."""
    return pearsonr(variable_x, variable_y).statistic


def calcular_promedio(valores):
    """Calcula el promedio de una variable."""
    return np.mean(valores)


def guardar_resultados(resultados, ruta):
    """Guarda los resultados del análisis."""
    joblib.dump(resultados, ruta)
