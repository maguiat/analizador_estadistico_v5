import re
import numpy as np
from scipy.stats import linregress


def analizar_regresion(x_raw: str, y_raw: str, x_new_raw: str = "", alpha_raw: str = ""):
    """
    Toma los textos crudos de X e Y, extrae números (coma o punto),
    calcula regresión lineal, correlación, r², r² ajustado, etc.
    Devuelve (resultados_dict, prediccion_y_hat_or_None).
    """
    # 1) Convertir comas a puntos
    x_fixed = (x_raw or "").replace(",", ".")
    y_fixed = (y_raw or "").replace(",", ".")

    # 2) Extraer números (enteros o decimales, con posible signo)
    pattern = r"-?\d+(?:\.\d+)?"
    x_nums = re.findall(pattern, x_fixed)
    y_nums = re.findall(pattern, y_fixed)

    X = np.array([float(v) for v in x_nums], dtype=float)
    Y = np.array([float(v) for v in y_nums], dtype=float)

    # Validaciones básicas
    if len(X) == 0 or len(Y) == 0:
        raise ValueError("Debés ingresar al menos un valor numérico para X y para Y.")
    if len(X) != len(Y) or len(X) < 2:
        raise ValueError(
            "Las listas X e Y deben tener la misma cantidad de valores numéricos "
            "y al menos 2 pares (2 observaciones)."
        )

    # Regresión lineal clásica
    reg = linregress(X, Y)
    n = len(X)
    x_mean = float(X.mean())
    y_mean = float(Y.mean())

    # Cálculo de r 'exacto'
    cov = float(np.sum((X - x_mean) * (Y - y_mean)) / (n - 1))
    var_x = float(np.sum((X - x_mean) ** 2) / (n - 1))
    var_y = float(np.sum((Y - y_mean) ** 2) / (n - 1))

    if var_x > 0 and var_y > 0:
        r = cov / np.sqrt(var_x * var_y)
    else:
        r = float("nan")

    r2 = r ** 2 if np.isfinite(r) else float("nan")

    # R² ajustado (como Infostat)
    if n > 2 and np.isfinite(r2):
        r2_aj = 1 - (1 - r2) * ((n - 1) / (n - 2))
    else:
        r2_aj = float("nan")

    porcentaje = r2_aj * 100 if np.isfinite(r2_aj) else float("nan")

    # Interpretación de r
    interpretacion_r = None
    if np.isfinite(r):
        absr = abs(r)
        if absr < 0.3:
            intensidad = "correlación débil"
        elif absr < 0.7:
            intensidad = "correlación moderada"
        else:
            intensidad = "correlación fuerte"

        signo = "positiva" if r > 0 else "negativa"
        interpretacion_r = f"Correlación {signo}, {intensidad}."
        
    # Interpretación del signo de la pendiente
    pendiente_signo = None
    if np.isfinite(reg.slope):
        if reg.slope > 0:
            pendiente_signo = "Cuando X aumenta, Y tiende a aumentar (pendiente positiva)."
        elif reg.slope < 0:
            pendiente_signo = "Cuando X aumenta, Y tiende a disminuir (pendiente negativa)."
        else:
            pendiente_signo = "La pendiente es aproximadamente cero: cambios en X no se asocian a cambios sistemáticos en Y."


    # Conclusión de significancia general al 5%
    conclusion_p = None
    conclusion_ajuste = None
    p_significativo_05 = None
    if reg.pvalue is not None and np.isfinite(reg.pvalue):
        p_significativo_05 = reg.pvalue < 0.05
        if p_significativo_05:
            conclusion_p = "La pendiente es significativa al 5% porque el p-value < 0,05."
            conclusion_ajuste = "El ajuste lineal es razonable porque la pendiente es significativa."
        else:
            conclusion_p = "La pendiente NO es significativa al 5% porque el p-value ≥ 0,05."
            conclusion_ajuste = "El ajuste lineal no es razonable porque la pendiente no es significativa."


    # Conclusión sobre R² / porcentaje explicado
    conclusion_r2 = None
    if np.isfinite(porcentaje):
        conclusion_r2 = (
            f"El modelo explica aproximadamente el {round(porcentaje, 2)}% de la variabilidad de Y."
        )

    # Nivel de significancia α personalizado
    conclusion_alpha = None
    alpha_raw = (alpha_raw or "").strip()
    if alpha_raw:
        try:
            alpha = float(alpha_raw.replace(",", "."))
            if reg.pvalue < alpha:
                conclusion_alpha = f"La pendiente es significativa al nivel α = {alpha}."
            else:
                conclusion_alpha = f"La pendiente NO es significativa al nivel α = {alpha}."
        except ValueError:
            conclusion_alpha = "No se pudo interpretar el nivel de significancia α ingresado."

    resultados = {
        "pendiente": round(reg.slope, 6),
        "intercepto": round(reg.intercept, 6),
        "r": round(r, 6) if np.isfinite(r) else None,
        "r2": round(r2, 6) if np.isfinite(r2) else None,
        "r2_aj": round(r2_aj, 6) if np.isfinite(r2_aj) else None,
        "porcentaje": round(porcentaje, 2) if np.isfinite(porcentaje) else None,
        "stderr": round(reg.stderr, 6) if reg.stderr is not None else None,
        "pvalue": round(reg.pvalue, 6) if reg.pvalue is not None else None,
        "p_significativo_05": p_significativo_05,
        "conclusion_p": conclusion_p,
        "conclusion_ajuste": conclusion_ajuste,
        "conclusion_r2": conclusion_r2,
        "conclusion_alpha": conclusion_alpha,
        "interpretacion_r": interpretacion_r,
        "pendiente_signo": pendiente_signo,
        "X": X.tolist(),
        "Y": Y.tolist(),
        "n": n,
        "x_mean": round(x_mean, 4),
        "y_mean": round(y_mean, 4),
    }


    # Predicción: Y para X nuevo
    prediccion = None
    x_new_raw = (x_new_raw or "").strip()
    if x_new_raw:
        try:
            x_new = float(x_new_raw.replace(",", "."))
            y_hat = reg.intercept + reg.slope * x_new
            prediccion = round(float(y_hat), 4)
        except ValueError:
            # Si no se puede interpretar, simplemente no se muestra predicción
            prediccion = None

    return resultados, prediccion
