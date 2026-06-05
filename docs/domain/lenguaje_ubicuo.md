# Lenguaje Ubicuo

## Introducción

El Lenguaje Ubicuo (Ubiquitous Language) define la terminología oficial utilizada dentro del dominio del Sistema de Gestión de Trámites Estudiantiles. Su propósito es garantizar que desarrolladores, analistas y usuarios del negocio utilicen los mismos conceptos y significados durante el diseño e implementación del sistema.

---

## Términos del Dominio

| Término | Definición |
|----------|------------|
| Estudiante | Persona matriculada en la institución que puede solicitar trámites académicos. |
| Trámite | Solicitud formal realizada por un estudiante para gestionar un proceso académico o administrativo. |
| Solicitud | Información proporcionada por el estudiante para iniciar un trámite. |
| Estado del Trámite | Situación actual de un trámite dentro de su ciclo de vida. |
| Trámite Pendiente | Trámite que ha sido registrado pero aún no ha sido revisado. |
| Trámite Aprobado | Trámite aceptado por la institución. |
| Trámite Rechazado | Trámite denegado por incumplimiento de requisitos o criterios establecidos. |
| Historial de Cambios | Registro cronológico de modificaciones realizadas sobre un trámite. |
| Notificación | Mensaje enviado al estudiante para informar cambios relevantes en un trámite. |
| Evento de Dominio | Suceso importante ocurrido dentro del dominio que puede ser consumido por otros contextos. |

---

## Estados del Trámite

El ciclo de vida de un trámite está compuesto por los siguientes estados:

```text
PENDIENTE
   │
   ├──► APROBADO
   │
   └──► RECHAZADO
```

Regla de negocio:

- Un trámite rechazado no puede volver al estado aprobado.
- Todo trámite debe iniciar en estado pendiente.

---

## Eventos de Dominio

Los eventos utilizados dentro del sistema son:

| Evento | Descripción |
|----------|------------|
| TramiteCreadoEvent | Se genera cuando un estudiante registra un nuevo trámite. |
| TramiteAprobadoEvent | Se genera cuando un trámite es aprobado. |
| TramiteRechazadoEvent | Se genera cuando un trámite es rechazado. |

---

## Términos Prohibidos

Para mantener consistencia en el dominio, se evitarán nombres genéricos o ambiguos como:

- DataManager
- DataService
- GenericController
- Registro
- Objeto
- Elemento
- Información

En su lugar se utilizarán términos propios del dominio:

- Tramite
- Estudiante
- HistorialCambio
- Notificacion
- EstadoTramite

---

## Objetivo

Todos los componentes del sistema, incluyendo entidades, agregados, servicios de dominio, repositorios y casos de uso, deberán utilizar exclusivamente los términos definidos en este documento para garantizar una comunicación consistente entre el dominio y la implementación técnica.