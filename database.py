from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

usuario = "postgres"
contrasena = "admin123"
host = "localhost"
puerto = 5432
base_de_datos = "mi_api"

DATABASE_URL = f"postgresql://{usuario}:{contrasena}@{host}:{puerto}/{base_de_datos}"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

