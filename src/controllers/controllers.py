from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.config.database import get_db
from src.services.services import TramiteService

router = APIRouter(prefix="/tramites", tags=["Trámites"])

@router.post("/crear")
def crear(estudiante_id: int, tipo: str, motivo: str, db: Session = Depends(get_db)):
    return TramiteService.crear_tramite(db, estudiante_id, tipo, motivo)

@router.put("/{tramite_id}/estado")
def actualizar_estado(tramite_id: int, nuevo_estado: str, db: Session = Depends(get_db)):
    return TramiteService.actualizar_estado(db, tramite_id, nuevo_estado)