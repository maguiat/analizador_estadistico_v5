
import numpy as np
from scipy import stats

def calcular_estadisticas(datos):
    """Replica la lógica de la app original para Unidad 4."""
    datos = np.array(datos)

    resultados = {
        "Mínimo": float(np.min(datos)),
        "Máximo": float(np.max(datos)),
        "Media aritmética": float(np.mean(datos)),
        "Mediana": float(np.median(datos)),
        "Moda": float(stats.mode(datos, keepdims=True)[0][0]),
        "D.E (desv. estándar)": float(np.std(datos, ddof=1)),
        "CV o variabilidad relativa": float(np.std(datos, ddof=1) / np.mean(datos) * 100),
        "Variabilidad respecto a la media": float(np.mean(np.abs(datos - np.mean(datos)))),
        "MAD (Variabilidad respecto a la mediana)": float(np.median(np.abs(datos - np.median(datos)))),
        "Asimetría": float(stats.skew(datos, bias=False)),
        "Curtosis": float(stats.kurtosis(datos)),
        "Rango": float(np.max(datos) - np.min(datos)),
    }

    redondear_2dec = [
        "Media aritmética",
        "D.E (desv. estándar)",
        "CV o variabilidad relativa",
        "Asimetría",
        "Curtosis",
    ]

    for key in redondear_2dec:
        resultados[key] = round(resultados[key], 2)

    return resultados
