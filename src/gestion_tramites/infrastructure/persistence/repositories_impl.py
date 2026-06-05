from uuid import UUID
from sqlalchemy.orm import Session
from src.gestion_tramites.domain.repositories.tramite_repository import TramiteRepository
from src.gestion_tramites.domain.entities.tramite import Tramite
from src.gestion_tramites.domain.value_objects.value_objects import TipoTramite, MotivoTramite, EstadoTramite
from src.gestion_tramites.infrastructure.persistence.models_sql import TramiteSQL, HistorialSQL

class PostgresTramiteRepository(TramiteRepository):
    def __init__(self, db: Session):
        self.db = db

    def contar_pendientes(self, estudiante_id: int) -> int:
        return self.db.query(TramiteSQL).filter(
            TramiteSQL.estudiante_id == estudiante_id,
            TramiteSQL.estado == "PENDIENTE"
        ).count()

    def buscar_por_id(self, id: UUID) -> Tramite:
        model_sql = self.db.query(TramiteSQL).filter(TramiteSQL.id == str(id)).first()
        if not model_sql:
            return None
        return Tramite(
            id=UUID(model_sql.id),
            estudiante_id=model_sql.estudiante_id,
            tipo=TipoTramite(model_sql.tipo),
            motivo=MotivoTramite(model_sql.motivo),
            estado=EstadoTramite(model_sql.estado),
            fecha_creacion=model_sql.fecha_creacion
        )

    def guardar(self, tramite: Tramite) -> None:
        model_sql = self.db.query(TramiteSQL).filter(TramiteSQL.id == str(tramite.id)).first()
        
        if not model_sql:
            model_sql = TramiteSQL(
                id=str(tramite.id),
                estudiante_id=tramite.estudiante_id,
                tipo=tramite.tipo.valor,
                motivo=tramite.motivo.texto,
                estado=tramite.estado.value,
                fecha_creacion=tramite.fecha_creacion
            )
            self.db.add(model_sql)
        else:
            model_sql.estado = tramite.estado.value

        # Insertar historial generado por el agregado
        for cambio in tramite.historial:
            historial_sql = HistorialSQL(
                id=str(cambio.id),
                tramite_id=str(tramite.id),
                estado_anterior=cambio.estado_anterior.value if cambio.estado_anterior else None,
                estado_nuevo=cambio.estado_nuevo.value,
                fecha_cambio=cambio.fecha
            )
            self.db.add(historial_sql)

        self.db.commit()