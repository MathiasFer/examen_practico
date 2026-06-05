from src.shared.domain.events import TramiteAprobadoEvent
from src.notificaciones.application.handlers import NotificarEstudianteHandler

class BusEventosLocal:
    def publicar(self, evento):
        if isinstance(evento, TramiteAprobadoEvent):
            NotificarEstudianteHandler.procesar(evento)