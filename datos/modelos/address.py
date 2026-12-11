from datos.model_base import BaseModel
from peewee import AutoField, CharField, IntegerField, DateField, ForeignKeyField

class Address(BaseModel):
    id = AutoField()
    name = CharField(max_length=100,null=False)
    username = CharField(max_length=20,null=False)
    email = CharField(max_length=255,null=False)
    address = ForeignKeyField(index=True,null=False)
    fecha_nacimiento = DateField(null=False)
    genero = IntegerField(null=False)
    fecha_incorporacion = DateField(null=False)

    password = CharField(max_length=60, null=False)

    class Meta:
        table_name = 'addresses'