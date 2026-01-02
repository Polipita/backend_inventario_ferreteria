from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.producto import Producto
from app.models.categoria import Categoria
from app.schemas.producto_schema import producto_schema, productos_schema
from marshmallow import ValidationError

inventario_bp = Blueprint('inventario', __name__)


@inventario_bp.route('/productos', methods=['POST'])
def crear_producto():
    json_data = request.get_json()

    if not json_data:
        return jsonify({"error": "No se enviaron datos"}), 400

    try:
        data_validada = producto_schema.load(json_data)
        
        categoria = Categoria.query.get(data_validada['categoria_id'])
        if not categoria:
            return jsonify({"error": "La categoría especificada no existe"}), 404

        if Producto.query.filter_by(sku=data_validada['sku']).first():
            return jsonify({"error": "El SKU ya existe en el sistema"}), 409

        nuevo_producto = Producto(
            sku=data_validada['sku'],
            nombre=data_validada['nombre'],
            precio_unitario=data_validada['precio_unitario'],
            categoria_id=data_validada['categoria_id'],
            # stock_actual y created_at se llenan solos por defecto
            ubicacion=json_data.get('ubicacion', 'Bodega Central') # Opcional
        )

        db.session.add(nuevo_producto)
        db.session.commit()

        result = producto_schema.dump(nuevo_producto)
        return jsonify({
            "mensaje": "Producto registrado exitosamente",
            "producto": result
        }), 201  

    except ValidationError as err:
        return jsonify(err.messages), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@inventario_bp.route('/productos', methods=['GET'])
def listar_productos():
    lista_productos = Producto.query.all()
    
    result = productos_schema.dump(lista_productos) 
    return jsonify(result), 200


@inventario_bp.route('/productos/<string:sku>', methods=['GET'])
def obtener_producto(sku):
    producto = Producto.query.filter_by(sku=sku).first()
    
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404
        
    return jsonify(producto_schema.dump(producto)), 200