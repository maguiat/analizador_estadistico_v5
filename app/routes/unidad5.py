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

    # Resultados
    x_critico = None
    area = None
    t_critico = None

    # Estado UI
    active_tab = "cuantil"      # tab interno de Cálculos
    active_main = ""            # "" => Teoría; "calculos" => Cálculos
    errores = []

    # Valores para mantener inputs
    media = ""
    varianza = ""
    prob = ""

    z0 = ""
    z1 = ""

    gl = ""
    tipo_prob = "menor"
    prob_t = ""

    if request.method == "POST":
        active_main = request.form.get("active_main", "calculos")
        modo = request.form.get("modo", "cuantil")
        active_tab = modo

        try:
            if modo == "cuantil":
                media = request.form.get("media", "")
                varianza = request.form.get("varianza", "")
                prob = request.form.get("prob", "")

                media_f = float(media.replace(",", "."))
                var_f = float(varianza.replace(",", "."))
                x_critico = x_critico_normal(media_f, var_f, prob)

            elif modo == "area":
                z0 = request.form.get("z0", "")
                z1 = request.form.get("z1", "")

                z0_f = float(z0.replace(",", "."))
                z1_f = float(z1.replace(",", "."))
                area = area_entre_z(z0_f, z1_f)

            elif modo == "tstudent":
                gl = request.form.get("gl", "")
                tipo_prob = request.form.get("tipo_prob", "menor")
                prob_t = request.form.get("prob_t", "")

                gl_i = int(gl)
                t_critico = t_critico_student(gl_i, tipo_prob, prob_t)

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
        active_main=active_main,
        errores=errores,
        # valores para inputs
        media=media,
        varianza=varianza,
        prob=prob,
        z0=z0,
        z1=z1,
        gl=gl,
        tipo_prob=tipo_prob,
        prob_t=prob_t,
        scroll_resultado=(request.method == "POST"),
    )
