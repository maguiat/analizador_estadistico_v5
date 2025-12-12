
from flask import Flask
from .routes.index import index_bp
from .routes.unidad1 import unidad1
from .routes.unidad2 import unidad2
from .routes.unidad3 import unidad3
from .routes.unidad4 import unidad4
from .routes.unidad5 import unidad5
from .routes.unidad6 import unidad6
from .routes.unidad7 import unidad7
from .routes.buscar import buscar

def create_app():
    app = Flask(__name__)
    app.register_blueprint(index_bp)
    app.register_blueprint(unidad1)
    app.register_blueprint(unidad2)
    app.register_blueprint(unidad3)
    app.register_blueprint(unidad4)
    app.register_blueprint(unidad5)
    app.register_blueprint(unidad6)
    app.register_blueprint(unidad7)
    app.register_blueprint(buscar)
    return app
