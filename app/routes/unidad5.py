from flask import Blueprint, render_template, request
from app.services.markdown_service import render_markdown_with_index
from app.services.normal_service import x_critico_normal, area_entre_z, t_critico_student
import os

unidad5 = Blueprint("unidad5", __name__)

@unidad5.route("/unidad5", methods=["GET", "POST"])
def view():
    # Teoría
    path = os.path.join("app", "content", "unidad5.md")
    with open(path, "r", encoding="utf-8") as f:
        md = f.read()
    teoria_html, indice = render_markdown_with_index(md)

    x_critico = None
    area = None
    t_critico = None
    active_tab = "cuantil"
    errores = []

    if request.method == "POST":
        modo = request.form.get("modo", "cuantil")
        active_tab = modo

        try:
            if modo == "cuantil":
                media = float(request.form.get("media", "0").replace(",", "."))
                varianza = float(request.form.get("varianza", "0").replace(",", "."))
                p_raw = request.form.get("prob", "")
                x_critico = x_critico_normal(media, varianza, p_raw)

            elif modo == "area":
                z0 = float(request.form.get("z0", "0").replace(",", "."))
                z1 = float(request.form.get("z1", "0").replace(",", "."))
                area = area_entre_z(z0, z1)

            elif modo == "tstudent":
                gl = int(request.form.get("gl", "1"))
                tipo = request.form.get("tipo_prob", "menor")
                p_raw = request.form.get("prob_t", "")
                t_critico = t_critico_student(gl, tipo, p_raw)

        except Exception as e:
            errores.append(str(e))

    return render_template(
        "unidad5.html",
        titulo="Unidad 5 – Distribución Normal",
        contenido=teoria_html,
        indice=indice,
        x_critico=x_critico,
        area=area,
        t_critico=t_critico,
        active_tab=active_tab,
        errores=errores,
    )
