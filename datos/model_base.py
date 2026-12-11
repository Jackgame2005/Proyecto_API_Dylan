from datos.conexion import base_datos
from peewee import Model

database = base_datos()

class BaseModel(Model):
    class Meta:
        database = database

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        return self