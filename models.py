from sqlalchemy import Column, Integer, String, Boolean, Date
from database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    apellido = Column(String)
    email = Column(String, unique=True)
    fecha_nacimiento = Column(Date)
    activo = Column(Boolean, default=True)
    password = Column(String)
