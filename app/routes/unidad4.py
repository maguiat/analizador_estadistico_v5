from flask import Blueprint, render_template, request
from app.services.markdown_service import render_markdown_with_index
from app.services.estadistica import calcular_estadisticas
import os, re

unidad4 = Blueprint("unidad4", __name__)

@unidad4.route("/unidad4", methods=["GET", "POST"])
def view():
    # Teoría (markdown)
    path = os.path.join("app", "content", "unidad4.md")
    with open(path, "r", encoding="utf-8") as f:
        md = f.read()
    teoria_html, indice = render_markdown_with_index(md)

    resultados = None
    datos_str = ""
    metricas_sel = []
    errores = []
    active_tab = ""  # por defecto abre Teoría

    metricas_disponibles = [
        "Mínimo",
        "Máximo",
        "Media aritmética",
        "Mediana",
        "Moda",
        "D.E (desv. estándar)",
        "CV (Coeficiente de variación)",
        "Variabilidad respecto a la media",
        "MAD (Variabilidad respecto a la mediana)",
        "Asimetría",
        "Curtosis",
        "Rango",
    ]

    if request.method == "POST":
        active_tab = request.form.get("active_tab", "calculos")
        datos_str = request.form.get("datos", "")
        metricas_sel = request.form.getlist("metricas")

        if not datos_str.strip():
            errores.append("Ingresá datos en el campo 'Datos'.")
        if not metricas_sel:
            errores.append("Seleccioná al menos una métrica.")

        # Permitir coma decimal y punto decimal
        datos_normalizados = datos_str.replace(",", ".")
        limpio = re.findall(r"[-+]?\d*\.?\d+", datos_normalizados)
        datos = [float(x) for x in limpio] if limpio else []

        if datos_str.strip() and not datos:
            errores.append("No se detectaron números válidos. Usá números separados por espacio, coma o enter.")

        if not errores and datos and metricas_sel:
            est = calcular_estadisticas(datos)
            resultados = {m: est[m] for m in metricas_sel if m in est}

    return render_template(
        "unidad4.html",
        titulo="Unidad 4 – Medidas descriptivas",
        contenido=teoria_html,
        indice=indice,
        resultados=resultados,
        datos=datos_str,              # <-- ahora coincide con {{ datos }} en el html
        metricas_disponibles=metricas_disponibles,
        metricas_sel=metricas_sel,
        errores=errores,
        active_tab=active_tab,
        scroll_resultado=(request.method == "POST"),
    )
