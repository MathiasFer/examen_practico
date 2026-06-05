from uuid import UUID, uuid4
from datetime import datetime
from typing import List
from src.gestion_tramites.domain.value_objects.value_objects import EstadoTramite, TipoTramite, MotivoTramite
from src.shared.domain.events import TramiteAprobadoEvent # Evento del Shared Kernel

class HistorialCambio:
    def __init__(self, estado_anterior: EstadoTramite, estado_nuevo: EstadoTramite, id: uuid4 = None):
        self.id = id or uuid4()
        self.estado_anterior = estado_anterior
        self.estado_nuevo = estado_nuevo
        self.fecha = datetime.now()

class Tramite:
    def __init__(self, estudiante_id: int, tipo: TipoTramite, motivo: MotivoTramite, id: UUID = None, estado: EstadoTramite = EstadoTramite.PENDIENTE, fecha_creacion: datetime = None):
        self.id = id or uuid4()
        self.estudiante_id = estudiante_id
        self.tipo = tipo
        self.motivo = motivo
        self._estado = estado
        self.fecha_creacion = fecha_creacion or datetime.now()
        self.historial: List[HistorialCambio] = []
        self.eventos: List[object] = [] # Cola de eventos listos para despachar

    @property
    def estado(self) -> EstadoTramite:
        return self._estado

    def aprobar(self):
        if self._estado == EstadoTramite.RECHAZADO:
            raise ValueError("Invariante Rota: Un trámite rechazado no puede ser aprobado.")
        
        self.historial.append(HistorialCambio(self._estado, EstadoTramite.APROBADO))
        self._estado = EstadoTramite.APROBADO
        
        # Encolamos el evento de dominio compartido
        self.eventos.append(
            TramiteAprobadoEvent(tramite_id=self.id, estudiante_id=self.estudiante_id)
        )

    def rechazar(self):
        self.historial.append(HistorialCambio(self._estado, EstadoTramite.RECHAZADO))
        self._estado = EstadoTramite.RECHAZADO