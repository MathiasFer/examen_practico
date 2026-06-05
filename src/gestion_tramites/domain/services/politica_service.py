from src.gestion_tramites.domain.repositories.tramite_repository import TramiteRepository

class PoliticaSaturacionService:
    def __init__(self, repository: TramiteRepository):
        self._repository = repository
    def permite_creacion(self, estudiante_id: int) -> bool:
        return self._repository.contar_pendientes(estudiante_id) < 2