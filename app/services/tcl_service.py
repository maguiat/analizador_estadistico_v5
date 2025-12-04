
import re
import numpy as np
from scipy import stats

def _parse_lista(cadena: str):
    """
    Extrae números de un texto (0 1 2 3, 0.1 0,2 etc.) y devuelve lista de floats.
    Acepta coma o punto como separador decimal.
    """
    nums = re.findall(r"[-+]?\d*\.?,?\d+", cadena)
    return [float(x.replace(",", ".")) for x in nums]

def convertir_prob(valor: str) -> float:
    """
    Convierte entradas como '0,75', '0.75', '75%' a probabilidad en [0,1].
    """
    valor = valor.strip().replace(",", ".")
    if not valor:
        raise ValueError("La probabilidad no puede estar vacía.")
    if valor.endswith("%"):
        return float(valor[:-1]) / 100
    return float(valor)

# ---------- BLOQUE 1: distribución discreta X ~ (xs, p(x)) ----------

def mu_sigma_desde_xs_ps(xs_raw: str, ps_raw: str, sigma_raw: str, n: int):
    """
    A partir de valores x y probabilidades p(x), calcula:
    - mu: media poblacional
    - sigma: desvío estándar poblacional (o el ingresado)
    - sigma_xbar: desvío de la media muestral (sigma / sqrt(n))
    """
    xs = _parse_lista(xs_raw)
    ps = _parse_lista(ps_raw)

    if not xs or not ps:
        raise ValueError("Debés ingresar al menos un valor x y p(x).")

    if len(xs) != len(ps):
        raise ValueError("La cantidad de valores x y p(x) debe coincidir.")

    total_p = sum(ps)
    if total_p == 0:
        raise ValueError("La suma de las probabilidades no puede ser cero.")

    ps = [p / total_p for p in ps]

    mu = sum(x * p for x, p in zip(xs, ps))

    sigma_raw = (sigma_raw or "").strip().replace(",", ".")
    if sigma_raw == "":
        var = sum(((x - mu) ** 2) * p for x, p in zip(xs, ps))
        sigma = float(np.sqrt(var))
    else:
        sigma = float(sigma_raw)

    sigma_xbar = sigma / np.sqrt(n)

    return float(mu), float(sigma), float(sigma_xbar)

def prob_media_muestral(mu: float, sigma_xbar: float, tipo: str, a_str: str, b_str: str | None = None):
    """
    Calcula P(X̄ >= a), P(X̄ <= a) o P(a <= X̄ <= b) según 'tipo'.
    """
    def conv(v):
        if v is None or str(v).strip() == "":
            return None
        return float(str(v).strip().replace(",", "."))

    if sigma_xbar <= 0:
        raise ValueError("σₓ̄ debe ser mayor que cero.")

    if tipo in ("mayor", "menor"):
        a = conv(a_str)
        if a is None:
            raise ValueError("El valor a no puede estar vacío.")
        z = (a - mu) / sigma_xbar
        if tipo == "mayor":
            prob = 1 - stats.norm.cdf(z)
        else:
            prob = stats.norm.cdf(z)
        return round(float(prob), 4)

    elif tipo == "entre":
        a = conv(a_str)
        b = conv(b_str)
        if a is None or b is None:
            raise ValueError("Los valores a y b no pueden estar vacíos.")
        z1 = (a - mu) / sigma_xbar
        z2 = (b - mu) / sigma_xbar
        prob = stats.norm.cdf(z2) - stats.norm.cdf(z1)
        return round(float(prob), 4)

    else:
        raise ValueError("Tipo de probabilidad no válido.")

# ---------- BLOQUE 2: población normal (μ, σ, n) ----------

def sigma_xbar_desde_parametros(mu_str: str, sigma_str: str, n_str: str):
    """
    A partir de μ, σ y n (como strings), calcula:
    - mu, sigma, n, sigma_xbar
    """
    mu = float(mu_str.replace(",", "."))
    sigma = float(sigma_str.replace(",", "."))
    n = int(n_str)
    if n <= 0:
        raise ValueError("n debe ser mayor que cero.")
    sigma_xbar = sigma / np.sqrt(n)
    return mu, sigma, n, sigma_xbar

def prob_media_muestral_param(mu: float, sigma_xbar: float, tipo: str, a_str: str, b_str: str | None = None):
    """
    Igual que prob_media_muestral, pero pensado para el formulario de parámetros.
    """
    return prob_media_muestral(mu, sigma_xbar, tipo, a_str, b_str)

def xcrit_media(mu: float, sigma_xbar: float, p_raw: str):
    """
    Calcula x crítico tal que P(X̄ < x) = p para la media muestral.
    """
    p = convertir_prob(p_raw)
    z = stats.norm.ppf(p)
    xcrit = mu + z * sigma_xbar
    return round(float(xcrit), 4)
