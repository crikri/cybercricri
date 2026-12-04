from datos.conexion import conectar_db
from peewee import Model

database = conectar_db()


class BaseModel(Model):
    class Meta:
        database = database

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
