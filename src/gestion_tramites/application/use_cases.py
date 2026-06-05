from uuid import UUID
from src.gestion_tramites.domain.entities.tramite import Tramite
from src.gestion_tramites.domain.value_objects.value_objects import TipoTramite, MotivoTramite
from src.gestion_tramites.domain.repositories.tramite_repository import TramiteRepository
from src.gestion_tramites.domain.services.politica_service import PoliticaSaturacionService

class CrearTramiteUseCase:
    def __init__(self, repository: TramiteRepository):
        self._repository = repository
        self._politica = PoliticaSaturacionService(repository)

    def ejecutar(self, estudiante_id: int, tipo_str: str, motivo_str: str):
        if not self._politica.permite_creacion(estudiante_id):
            raise ValueError("Política Académica Violada: El estudiante supera el límite de 2 trámites PENDIENTES.")

        tipo = TipoTramite(tipo_str)
        motivo = MotivoTramite(motivo_str)
        
        nuevo_tramite = Tramite(estudiante_id=estudiante_id, tipo=tipo, motivo=motivo)
        self._repository.guardar(nuevo_tramite)
        return nuevo_tramite

class AprobarTramiteUseCase:
    def __init__(self, repository: TramiteRepository, bus_eventos):
        self._repository = repository
        self._bus_eventos = bus_eventos # Bus inyectado para desacoplar contextos

    def ejecutar(self, tramite_id: str):
        tramite = self._repository.buscar_por_id(UUID(tramite_id))
        if not tramite:
            raise KeyError("El trámite solicitado no existe en los registros.")

        # Lógica de la raíz del Agregado
        tramite.aprobar()
        self._repository.guardar(tramite)

        # Despachar eventos fuera del Bounded Context hacia el Shared Kernel
        for evento in tramite.eventos:
            self._bus_eventos.publicar(evento)
        tramite.eventos.clear() # Limpiar cola local
        
        return tramite