from marshmallow import Schema, fields

class CategoriaSchema(Schema):
    class Meta:
        ordered = True

    id = fields.Int(dump_only=True) 
    nombre = fields.Str(required=True, error_messages={"required": "El nombre es obligatorio"})
    descripcion = fields.Str() 

categoria_schema = CategoriaSchema()
categorias_schema = CategoriaSchema(many=True)