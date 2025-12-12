import os
from flask import Blueprint, render_template, request
from app.services.markdown_service import render_markdown_with_index
from app.services.regresion_service import analizar_regresion

unidad7 = Blueprint("unidad7", __name__)

@unidad7.route("/unidad7", methods=["GET", "POST"])
def view():
    # Teoría desde markdown
    path = os.path.join("app", "content", "unidad7.md")
    with open(path, "r", encoding="utf-8") as f:
        md = f.read()
    teoria_html, indice = render_markdown_with_index(md)

    errores: list[str] = []
    resultados = None
    prediccion = None

    # Para mantener lo último escrito en el form
    x_vals = ""
    y_vals = ""
    x_new = ""
    alpha = ""

    # Tabs principales
    active_main = ""  # "" => Teoría; "calculos" => Cálculos

    if request.method == "POST":
        active_main = request.form.get("active_main", "calculos")
        x_vals = request.form.get("x_vals", "")
        y_vals = request.form.get("y_vals", "")
        x_new = request.form.get("x_new", "")
        alpha = request.form.get("alpha", "").strip()

        try:
            resultados, prediccion = analizar_regresion(x_vals, y_vals, x_new, alpha)
        except Exception as e:
            errores.append(str(e))
            resultados = None
            prediccion = None

    return render_template(
        "unidad7.html",
        titulo="Unidad 7 – Regresión lineal",
        contenido=teoria_html,
        indice=indice,
        errores=errores,
        resultados=resultados,
        prediccion=prediccion,
        x_vals=x_vals,
        y_vals=y_vals,
        x_new=x_new,
        alpha=alpha,
        active_main=active_main,
        scroll_resultado=(request.method == "POST"),
    )
