from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from src.shared.infrastructure.database import Base

class TramiteSQL(Base):
    __tablename__ = "tramites_ddd"

    id = Column(String(36), primary_key=True)
    estudiante_id = Column(Integer, nullable=False)
    tipo = Column(String(50), nullable=False)
    motivo = Column(Text, nullable=False)
    estado = Column(String(20), nullable=False)
    fecha_creacion = Column(DateTime, nullable=False)

class HistorialSQL(Base):
    __tablename__ = "historial_tramites"

    id = Column(String(36), primary_key=True)
    tramite_id = Column(String(36), ForeignKey("tramites_ddd.id", ondelete="CASCADE"), nullable=False)
    estado_anterior = Column(String(20))
    estado_nuevo = Column(String(20), nullable=False)
    fecha_cambio = Column(DateTime, nullable=False)