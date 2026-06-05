from src.shared.domain.events import TramiteAprobadoEvent

class NotificarEstudianteHandler:
    @staticmethod
    def procesar(evento: TramiteAprobadoEvent):
        print("\n" + "═"*65)
        print(f" [BOUNDED CONTEXT: NOTIFICACIONES] Alerta del Sistema")
        print(f" Despachando correo institucional al Estudiante ID: {evento.estudiante_id}")
        print(f" Notificación: El trámite con UUID [{evento.tramite_id}] fue APROBADO.")
        print(f" Registro de auditoría horaria: {evento.fecha_ocurrencia}")
        print("═"*65 + "\n")