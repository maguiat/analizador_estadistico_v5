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

def t_critico_student(gl: int, tipo: str, p_raw: str) -> float:
    """Calcula t crítico para la distribución t de Student.

    gl   : grados de libertad (df)
    tipo : 'menor' para P(T < t), 'mayor' para P(T > t)
    p_raw: probabilidad en formato '0,95', '0.95' o '5%'
    """
    p = convertir_prob(p_raw)
    if tipo == "menor":
        t = stats.t.ppf(p, gl)
    elif tipo == "mayor":
        t = stats.t.ppf(1 - p, gl)
    else:
        raise ValueError("Tipo de probabilidad no válido. Use 'menor' o 'mayor'.")
    return round(float(t), 3)
