from pydantic import BaseModel
from datetime import date

class UsuarioCrear (BaseModel):
    nombre: str
    apellido: str
    email: str
    fecha_nacimiento: date

class UsuarioRespuesta(BaseModel):
    id: int
    nombre: str
    apellido: str
    email: str
    activo: bool

    class Config:
        from_attributes = True
