from datos.conexion import conectar_db
from datos.model_base import BaseModel
from peewee import Model, AutoField, CharField, IntegerField, DateField, BooleanField, ForeignKeyField


class Address(BaseModel):
    id = AutoField()
    name = CharField(max_length=25, null=False)
    username = CharField(max_length=20, null=False)
    email = CharField(max_length=255, null=False)
    fecha_nacimiento = DateField(null=True)
    genero = IntegerField(null=False)
    fecha_incorporacion = DateField(null=False)
    habilitado = BooleanField(default=True)
    password = CharField(max_length=60, null=True)

    class Meta:
        table_name = 'usuarios'
