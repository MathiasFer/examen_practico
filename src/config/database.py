import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# conexión ORM
engine = create_engine(DATABASE_URL)

# sesiones para BD
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Clase base para mapear los modelos de las tablas
Base = declarative_base()

# Dependencia técnica para los controladores
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()