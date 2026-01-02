from flask import Blueprint, jsonify
from app.extensions import db
from app.models.producto import Producto
from app.models.movimiento import Movimiento
from sqlalchemy import func, desc # Importamos funciones SQL: SUM, COUNT, ORDER BY

reportes_bp = Blueprint('reportes', __name__)


@reportes_bp.route('/dashboard', methods=['GET'])
def obtener_kpis():
    
    valor_total = db.session.query(
        func.sum(Producto.precio_unitario * Producto.stock_actual)
    ).scalar() or 0 

    productos_criticos = Producto.query.filter(
        Producto.stock_actual <= 5
    ).count()

    total_items = Producto.query.count()

    return jsonify({
        "valor_inventario_pe": round(valor_total, 2), # Redondear a 2 decimales
        "productos_stock_critico": productos_criticos,
        "total_skus_registrados": total_items,
        "mensaje": "Datos generados al instante"
    }), 200


@reportes_bp.route('/alertas-stock', methods=['GET'])
def alertas_stock():
    productos = Producto.query.filter(
        Producto.stock_actual <= Producto.stock_minimo
    ).all()
    
    resultado = []
    for p in productos:
        resultado.append({
            "sku": p.sku,
            "nombre": p.nombre,
            "stock_actual": p.stock_actual,
            "stock_minimo": p.stock_minimo,
            "ubicacion": p.ubicacion
        })

    return jsonify(resultado), 200


@reportes_bp.route('/movimientos-recientes', methods=['GET'])
def movimientos_recientes():
    
    movimientos = Movimiento.query.order_by(
        desc(Movimiento.fecha)
    ).limit(10).all()
    
    resultado = []
    for m in movimientos:
        resultado.append({
            "fecha": m.fecha.strftime('%Y-%m-%d %H:%M:%S'), 
            "tipo": m.tipo, 
            "producto": m.producto.nombre, 
            "cantidad": m.cantidad,
            "motivo": m.motivo
        })

    return jsonify(resultado), 200