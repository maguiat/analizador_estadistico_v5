import os
import re
from flask import Blueprint, render_template, request, jsonify

buscar = Blueprint("buscar", __name__)

CONTENT_PATH = os.path.join("app", "content")

@buscar.route("/buscar")
def view():
    query = request.args.get("q", "").strip()
    resultados = []

    if query:
        pattern = re.compile(re.escape(query), re.IGNORECASE)

        for archivo in os.listdir(CONTENT_PATH):
            if not archivo.endswith(".md"):
                continue

            unidad = archivo.replace(".md", "")
            path = os.path.join(CONTENT_PATH, archivo)

            with open(path, "r", encoding="utf-8") as f:
                texto = f.read()

            for match in pattern.finditer(texto):
                inicio = max(match.start() - 60, 0)
                fin = min(match.end() + 60, len(texto))
                fragmento = texto[inicio:fin].replace("\n", " ")

                resultados.append({
                    "unidad": unidad,
                    "fragmento": fragmento,
                    "pos": match.start()
                })

    return render_template(
        "buscar.html",
        query=query,
        resultados=resultados
    )

@buscar.route("/buscar_api")
def buscar_api():
    query = request.args.get("q", "").strip()
    resultados = []

    if len(query) < 2:
        return jsonify(resultados)

    pattern = re.compile(re.escape(query), re.IGNORECASE)

    for archivo in os.listdir(CONTENT_PATH):
        if not archivo.endswith(".md"):
            continue

        unidad = archivo.replace(".md", "")
        path = os.path.join(CONTENT_PATH, archivo)

        with open(path, "r", encoding="utf-8") as f:
            texto = f.read()

        for match in pattern.finditer(texto):
            inicio = max(match.start() - 40, 0)
            fin = min(match.end() + 40, len(texto))
            fragmento = texto[inicio:fin].replace("\n", " ")

            resultados.append({
                "unidad": unidad,
                "fragmento": fragmento
            })

            if len(resultados) >= 8:
                break

    return jsonify(resultados)
