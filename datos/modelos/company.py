from datos.model_base import BaseModel
from peewee import AutoField, CharField, IntegerField, DateField, BooleanField, ForeignKeyField
from datos.modelos.address import Address


class Company(BaseModel):
    id = AutoField()
    username = CharField(max_length=25, null=False)
    username = CharField(max_length=20, null=False)
    email = CharField(max_length=255, null=False)
    address = ForeignKeyField(Address, null=False)
    phone = CharField(max_length=30, null=False)
    website = CharField(max_length=255, null=False)
    company = ForeignKeyField

    class Meta:
        table_name = 'usuarios'
