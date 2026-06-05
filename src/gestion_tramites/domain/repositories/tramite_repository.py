from abc import ABC, abstractmethod
from uuid import UUID
from src.gestion_tramites.domain.entities.tramite import Tramite

class TramiteRepository(ABC):
    @abstractmethod
    def guardar(self, tramite: Tramite) -> None:
        pass
    @abstractmethod
    def buscar_por_id(self, id: UUID) -> Tramite:
        pass
    @abstractmethod
    def contar_pendientes(self, estudiante_id: int) -> int:
        pass