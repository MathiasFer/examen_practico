from sqlalchemy.orm import Session
from src.models.models import TramiteModel
from fastapi import HTTPException

class TramiteService:
    @staticmethod
    def crear_tramite(db: Session, estudiante_id: int, tipo: str, motivo: str):
        # Validaciones de negocio técnicas
        if not tipo or tipo.upper() not in ["JUSTIFICACION", "REINGRESO"]:
            raise HTTPException(status_code=400, detail="Tipo inválido. Solo 'JUSTIFICACION' o 'REINGRESO'.")
        if len(motivo) < 10:
            raise HTTPException(status_code=400, detail="El motivo debe tener mínimo 10 caracteres.")

        nuevo = TramiteModel(estudiante_id=estudiante_id, tipo=tipo.upper(), motivo=motivo)
        db.add(nuevo)
        db.commit()
        db.refresh(nuevo)
        return nuevo

    @staticmethod
    def actualizar_estado(db: Session, tramite_id: int, nuevo_estado: str):
        nuevo_estado = nuevo_estado.upper()
        if nuevo_estado not in ["APROBADO", "RECHAZADO"]:
            raise HTTPException(status_code=400, detail="Estado inválido. Solo 'APROBADO' o 'RECHAZADO'.")

        tramite = db.query(TramiteModel).filter(TramiteModel.id == tramite_id).first()
        if not tramite:
            raise HTTPException(status_code=404, detail="Trámite no encontrado.")

        # Regala de negocio: si está rechazado, no se puede aprobar
        if tramite.estado == "RECHAZADO" and nuevo_estado == "APROBADO":
            raise HTTPException(status_code=400, detail="No se puede aprobar un trámite rechazado.")

        tramite.estado = nuevo_estado
        db.commit()
        db.refresh(tramite)
        return tramite