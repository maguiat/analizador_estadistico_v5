from flask import Blueprint, render_template, request
from app.services.markdown_service import render_markdown_with_index
from app.services.estadistica import calcular_estadisticas
import os, re

unidad4 = Blueprint("unidad4", __name__)

@unidad4.route("/unidad4", methods=["GET", "POST"])
def view():
    # =========================
    # TEORÍA (Markdown)
    # =========================
    path = os.path.join("app", "content", "unidad4.md")
    with open(path, "r", encoding="utf-8") as f:
        md = f.read()
    teoria_html, indice = render_markdown_with_index(md)

    # =========================
    # ESTADO INICIAL
    # =========================
    resultados = None
    datos_str = ""
    metricas_sel = []
    errores = []
    active_tab = ""  # abre Teoría por defecto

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

    # =========================
    # POST
    # =========================
    if request.method == "POST":
        active_tab = request.form.get("active_tab", "calculos")
        datos_str = request.form.get("datos", "")
        metricas_sel = request.form.getlist("metricas")

        if not datos_str.strip():
            errores.append("Ingresá datos en el campo 'Datos'.")
        if not metricas_sel:
            errores.append("Seleccioná al menos una métrica.")

        # Normalizar coma decimal
        datos_normalizados = datos_str.replace(",", ".")
        numeros = re.findall(r"[-+]?\d*\.?\d+", datos_normalizados)
        datos = [float(x) for x in numeros] if numeros else []

        if datos_str.strip() and not datos:
            errores.append(
                "No se detectaron números válidos. Usá números separados por espacio, coma o enter."
            )

        if not errores:
            est = calcular_estadisticas(datos)
            print(est)


            resultados = {}

            for m in metricas_sel:
                # ---- CASO ESPECIAL: CV ----
                if m in (
                    "CV (Coeficiente de variación)",
                    "Variabilidad respecto a la media",
                ):
                    for k in [
                        "CV o variabilidad relativa",
                        "CV (Coeficiente de variación)",
                        "CV",
                        "Coeficiente de variación",
                        "Coeficiente de Variación",
                        "Variabilidad relativa",
                    ]:

                        if k in est:
                            resultados[m] = est[k]
                            break
                    continue

                # ---- RESTO DE MÉTRICAS ----
                if m in est:
                    resultados[m] = est[m]

    return render_template(
        "unidad4.html",
        titulo="Unidad 4 – Medidas descriptivas",
        contenido=teoria_html,
        indice=indice,
        resultados=resultados,
        datos=datos_str,
        metricas_disponibles=metricas_disponibles,
        metricas_sel=metricas_sel,
        errores=errores,
        active_tab=active_tab,
        scroll_resultado=(request.method == "POST"),
    )
