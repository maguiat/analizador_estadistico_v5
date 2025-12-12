from flask import Blueprint, render_template, request
from app.services.markdown_service import render_markdown_with_index
from app.services.tcl_service import (
    mu_sigma_desde_xs_ps,
    prob_media_muestral,
    sigma_xbar_desde_parametros,
    prob_media_muestral_param,
    xcrit_media,
)
import os

unidad6 = Blueprint("unidad6", __name__)

@unidad6.route("/unidad6", methods=["GET", "POST"])
def view():
    # Teoría
    path = os.path.join("app", "content", "unidad6.md")
    with open(path, "r", encoding="utf-8") as f:
        md = f.read()
    teoria_html, indice = render_markdown_with_index(md)

    # Tabs principales
    active_main = ""  # "" => Teoría, "calculos" => Cálculos

    # Tab interno (discreta/param)
    active_tab = "discreta"
    errores: list[str] = []

    # --- Discreta ---
    xs_text = ""
    ps_text = ""
    sigma_text = ""
    n_discreta = ""
    tipo_discreta = "mayor"
    a_discreta = ""
    b_discreta = ""
    resultado_discreta = None
    tabla_discreta = None

    # --- Parámetros (normal poblacional) ---
    mu_param = ""
    sigma_param = ""
    n_param = ""
    modo_calc = "prob"
    tipo_prob_param = "menor"
    a_param = ""
    b_param = ""
    p_param = ""
    resultado_param = None
    xcrit_param = None
    tabla_param = None

    if request.method == "POST":
        active_main = request.form.get("active_main", "calculos")  # volver a Cálculos
        modo_tab = request.form.get("modo_tab", "discreta")
        active_tab = modo_tab

        try:
            # -------------------- TAB 1: DISTRIBUCIÓN DISCRETA --------------------
            if modo_tab == "discreta":
                xs_text = request.form.get("xs", "")
                ps_text = request.form.get("ps", "")
                sigma_text = request.form.get("sigma", "")
                n_discreta = request.form.get("n", "")
                tipo_discreta = request.form.get("tipo", "mayor")
                a_discreta = request.form.get("a", "")
                b_discreta = request.form.get("b", "")

                n_int = int(n_discreta)
                mu, sigma, sigma_xbar = mu_sigma_desde_xs_ps(
                    xs_text, ps_text, sigma_text, n_int
                )

                prob = prob_media_muestral(
                    mu, sigma_xbar, tipo_discreta, a_discreta, b_discreta
                )

                resultado_discreta = prob
                tabla_discreta = {
                    "Media poblacional μ": round(mu, 4),
                    "Desv. estándar σ": round(sigma, 4),
                    "Desv. media muestral σₓ̄": round(sigma_xbar, 4),
                }

            # -------------------- TAB 2: PARÁMETROS (μ, σ, n) --------------------
            elif modo_tab == "param":
                mu_param = request.form.get("mu", "")
                sigma_param = request.form.get("sigma", "")
                n_param = request.form.get("n", "")
                modo_calc = request.form.get("modo", "prob")

                mu, sigma, n_int, sigma_xbar = sigma_xbar_desde_parametros(
                    mu_param, sigma_param, n_param
                )

                tabla_param = {
                    "Media poblacional μ": round(mu, 4),
                    "Desv. estándar σ": round(sigma, 4),
                    "Desv. media muestral σₓ̄": round(sigma_xbar, 4),
                }

                if modo_calc == "prob":
                    tipo_prob_param = request.form.get("tipo_prob", "menor")
                    a_param = request.form.get("a", "")
                    b_param = request.form.get("b", "")
                    prob = prob_media_muestral_param(
                        mu, sigma_xbar, tipo_prob_param, a_param, b_param
                    )
                    resultado_param = prob

                elif modo_calc == "critico":
                    p_param = request.form.get("p", "")
                    xcrit_param = xcrit_media(mu, sigma_xbar, p_param)

        except Exception as e:
            errores.append(str(e))

    return render_template(
        "unidad6.html",
        titulo="Unidad 6 – Teorema Central del Límite",
        contenido=teoria_html,
        indice=indice,
        # tabs
        active_main=active_main,
        active_tab=active_tab,
        errores=errores,
        # TAB 1: discreta
        xs_text=xs_text,
        ps_text=ps_text,
        sigma_text=sigma_text,
        n_discreta=n_discreta,
        tipo_discreta=tipo_discreta,
        a_discreta=a_discreta,
        b_discreta=b_discreta,
        resultado_discreta=resultado_discreta,
        tabla_discreta=tabla_discreta,
        # TAB 2: parámetros
        mu_param=mu_param,
        sigma_param=sigma_param,
        n_param=n_param,
        modo_calc=modo_calc,
        tipo_prob_param=tipo_prob_param,
        a_param=a_param,
        b_param=b_param,
        p_param=p_param,
        resultado_param=resultado_param,
        xcrit_param=xcrit_param,
        tabla_param=tabla_param,
        scroll_resultado=(request.method == "POST"),
    )
