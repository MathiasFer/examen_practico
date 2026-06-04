# 📘 Diseño Estratégico DDD: Gestión de Trámites Estudiantiles

##  Contexto Acotado (Bounded Context): `gestion_tramites`
Este contexto delimita las reglas operativas para la recepción, análisis y resolución de solicitudes de justificación o reingreso académico.

##  Lenguaje Ubicuo (Ubiquitous Language)
* **Trámite (Tramite):** Es la raíz del agregado (Aggregate Root). Representa la solicitud formal del estudiante. Posee un ciclo de vida controlado.
* **Estudiante (Estudiante):** Actor del negocio que origina el Trámite. Identificado por un código numérico único.
* **Tipo de Trámite (TipoTramite):** Clasificación estricta de la solicitud. Solo se admiten: `JUSTIFICACION` o `REINGRESO`.
* **Motivo (MotivoTramite):** Sustento textual obligatorio provisto por el Estudiante. Debe ser explícito y detallado.
* **Estado del Trámite (EstadoTramite):** Situación actual de la solicitud en su ciclo de vida (`PENDIENTE`, `APROBADO`, `RECHAZADO`).
* **Historial de Cambio (HistorialCambio):** Entidad interna inmutable que registra las transiciones de estado del Trámite para fines de auditoría académica.

##  Invariantes y Políticas del Dominio
1.  **Invariante del Motivo:** Un motivo de trámite no puede ser ambiguo; requiere una longitud mínima de 10 caracteres.
2.  **Invariante de Estado (Ciclo de Vida):** Un trámite en estado `RECHAZADO` es terminal; no puede ser modificado a `APROBADO` bajo ninguna circunstancia.
3.  **Política de Saturación (Domain Service):** Para evitar sobrecarga administrativa, un Estudiante tiene prohibido mantener más de dos (2) trámites simultáneos en estado `PENDIENTE`.