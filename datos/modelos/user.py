from peewee import AutoField, CharField, ForeignKeyField

from datos.model_base import BaseModel
from datos.modelos.address import Address
from datos.modelos.company import Company

class Usuario(BaseModel):
    id = AutoField()
    name = CharField(max_length=100,null=False)
    username = CharField(max_length=20,null=False)
    email = CharField(max_length=255,null=False)
    address = ForeignKeyField(Address,null=False)
    phone = CharField(max_length=15,null=False)
    website = CharField(max_length=255,null=False)
    company = ForeignKeyField(Company,null=False)

    class Meta:
        table_name = 'users'