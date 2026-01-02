from app.extensions import db
from datetime import datetime

class Movimiento(db.Model):
    __tablename__ = 'movimientos'

    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(10), nullable=False) 
    cantidad = db.Column(db.Integer, nullable=False)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    motivo = db.Column(db.String(100)) 
    
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)