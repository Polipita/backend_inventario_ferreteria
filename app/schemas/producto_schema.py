from marshmallow import Schema, fields

class ProductoSchema(Schema):
    class Meta:
        ordered = True

    id = fields.Int(dump_only=True)
    sku = fields.Str(required=True)
    nombre = fields.Str(required=True)
    precio_unitario = fields.Float(required=True)
    stock_actual = fields.Int(dump_only=True) # El stock no se edita directo, se cambia por movimientos
    categoria_id = fields.Int(required=True)
    # Podemos incluir el nombre de la categoría para que se vea bonito en el JSON
    categoria_nombre = fields.Method("get_categoria_nombre")

    def get_categoria_nombre(self, obj):
        # Si el producto tiene categoría, devuelve su nombre, sino None
        return obj.categoria.nombre if obj.categoria else None

# Instancias para usar en las rutas
producto_schema = ProductoSchema()            # Para un solo producto
productos_schema = ProductoSchema(many=True)  # Para una lista de productos