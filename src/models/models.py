from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from src.config.database import Base

class TramiteModel(Base):
    __tablename__ = "tramites"

    id = Column(Integer, primary_key=True, index=True)
    estudiante_id = Column(Integer, nullable=False)
    tipo = Column(String(50), nullable=False)
    motivo = Column(Text, nullable=False)
    estado = Column(String(20), default="PENDIENTE")
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now())