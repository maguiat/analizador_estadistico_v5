
from flask import Blueprint, render_template
from app.services.markdown_service import render_markdown_with_index
import os

unidad2 = Blueprint('unidad2', __name__)

@unidad2.route('/unidad2')
def view():
    path = os.path.join('app', 'content', 'unidad2.md')
    with open(path, 'r', encoding='utf-8') as f:
        md = f.read()
    html, index = render_markdown_with_index(md)
    return render_template('teoria_base.html', contenido=html, indice=index, titulo='Unidad 2')
