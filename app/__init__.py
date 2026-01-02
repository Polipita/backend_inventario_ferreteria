from flask import Flask
from app.config import Config
from app.extensions import db, migrate

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    
    db.init_app(app)
    migrate.init_app(app, db)

    
    from app.routes.inventario_bp import inventario_bp
    app.register_blueprint(inventario_bp, url_prefix='/api/v1/inventario')

    from app.routes.reportes_bp import reportes_bp
    app.register_blueprint(reportes_bp, url_prefix='/api/v1/reportes')

    return app