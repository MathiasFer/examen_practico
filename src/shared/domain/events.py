from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

@dataclass(frozen=True)
class TramiteAprobadoEvent:
    tramite_id: UUID
    estudiante_id: int
    fecha_ocurrencia: datetime = datetime.now()