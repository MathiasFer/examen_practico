from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.shared.infrastructure.database import get_db
from src.gestion_tramites.infrastructure.persistence.repositories_impl import PostgresTramiteRepository
from src.gestion_tramites.application.use_cases import CrearTramiteUseCase, AprobarTramiteUseCase
from src.notificaciones.infrastructure.bus import BusEventosLocal

router = APIRouter(prefix="/ddd", tags=["Arquitectura Estricta - DDD"])
bus_comunicaciones = BusEventosLocal()

@router.post("/tramites/crear")
def crear_solicitud(estudiante_id: int, tipo: str, motivo: str, db: Session = Depends(get_db)):
    repo = PostgresTramiteRepository(db)
    use_case = CrearTramiteUseCase(repo)
    try:
        resultado = use_case.ejecutar(estudiante_id, tipo, motivo)
        return {"status": "Éxito", "tramite_id": str(resultado.id)}
    except ValueError as val_err:
        raise HTTPException(status_code=400, detail=str(val_err))

@router.put("/tramites/{tramite_id}/aprobar")
def aprobar_solicitud(tramite_id: str, db: Session = Depends(get_db)):
    repo = PostgresTramiteRepository(db)
    use_case = AprobarTramiteUseCase(repo, bus_comunicaciones)
    try:
        resultado = use_case.ejecutar(tramite_id)
        return {"status": "Actualizado", "nuevo_estado": resultado.estado.value}
    except KeyError as k_err:
        raise HTTPException(status_code=404, detail=str(k_err))
    except ValueError as val_err:
        raise HTTPException(status_code=400, detail=str(val_err))