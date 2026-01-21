from marshmallow import Schema, fields

class ProductoSchema(Schema):
    class Meta:
        ordered = True

    id = fields.Int(dump_only=True)
    sku = fields.Str(required=True)
    nombre = fields.Str(required=True)
    precio_unitario = fields.Float(required=True)
    stock_actual = fields.Int(dump_only=True) 
    categoria_id = fields.Int(required=True)
    
    categoria_nombre = fields.Method("get_categoria_nombre")

    def get_categoria_nombre(self, obj):
        return obj.categoria.nombre if obj.categoria else None

producto_schema = ProductoSchema()            
productos_schema = ProductoSchema(many=True)  