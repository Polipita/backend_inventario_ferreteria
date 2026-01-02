from app.extensions import db
from datetime import datetime

class Producto(db.Model):
    __tablename__ = 'productos'

    id = db.Column(db.Integer, primary_key=True)
    sku = db.Column(db.String(20), unique=True, nullable=False)
    nombre = db.Column(db.String(50), nullable=False)
    precio_unitario = db.Column(db.Float, nullable=False)
    stock_actual = db.Column(db.Integer, default=0)
    ubicacion = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    categoria_id = db.Column(db.Integer, db.ForeignKey('categorias.id'), nullable=False)

    movimientos = db.relationship('Movimiento', backref='producto', lazy=True)

    def __repr__(self):
        return f'<Producto {self.sku}>'