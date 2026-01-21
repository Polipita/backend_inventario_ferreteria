from marshmallow import Schema, fields, validate

class MovimientoSchema(Schema):
    class Meta:
        ordered = True

    id = fields.Int(dump_only=True)
    tipo = fields.Str(required=True, validate=validate.OneOf(["ENTRADA", "SALIDA"]))
    cantidad = fields.Int(required=True, validate=validate.Range(min=1)) # No permitir negativos ni ceros
    fecha = fields.DateTime(dump_only=True) # La fecha la pone el servidor, no el usuario
    motivo = fields.Str(required=True)
    
    producto_id = fields.Int(required=True)

movimiento_schema = MovimientoSchema()
movimientos_schema = MovimientoSchema(many=True)