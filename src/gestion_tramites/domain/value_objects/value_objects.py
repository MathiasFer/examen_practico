from dataclasses import dataclass
from enum import Enum

class EstadoTramite(str, Enum):
    PENDIENTE = "PENDIENTE"
    APROBADO = "APROBADO"
    RECHAZADO = "RECHAZADO"

@dataclass(frozen=True)
class TipoTramite:
    valor: str
    def __post_init__(self):
        if self.valor.upper() not in ["JUSTIFICACION", "REINGRESO"]:
            raise ValueError("Tipo de trámite inválido para el negocio académico.")

@dataclass(frozen=True)
class MotivoTramite:
    texto: str
    def __post_init__(self):
        if len(self.texto) < 10:
            raise ValueError("Invariante Rota: El motivo debe tener mínimo 10 caracteres.")