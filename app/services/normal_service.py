
import numpy as np
from scipy import stats

def convertir_prob(valor: str) -> float:
    """Convierte entradas como '0,75', '0.75', '75%' a probabilidad en [0,1]."""
    valor = valor.strip().replace(",", ".")
    if valor.endswith("%"):
        return float(valor[:-1]) / 100
    return float(valor)

def x_critico_normal(media: float, varianza: float, p_raw: str) -> float:
    """Calcula x crítico tal que P(X < x) = p para X ~ N(media, varianza)."""
    sigma = float(np.sqrt(varianza))
    p = convertir_prob(p_raw)
    x = stats.norm.ppf(p, loc=media, scale=sigma)
    return round(float(x), 2)

def area_entre_z(z0: float, z1: float) -> float:
    """Área entre dos valores z en la Normal estándar."""
    area = stats.norm.cdf(z1) - stats.norm.cdf(z0)
    return round(float(area), 4)
