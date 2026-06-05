# Sistema de Gestion de Tramites Estudiantiles

## Arquitectura DDD por capas

Este proyecto muestra la evolucion de un sistema de tramites estudiantiles hacia una organizacion mas clara, mantenible y facil de explicar en un contexto academico.

La idea central es separar responsabilidades por capas y por contextos acotados:

- `shared`: piezas comunes del sistema.
- `gestion_tramites`: contexto principal del negocio.
- `notificaciones`: contexto de soporte para eventos.

---

## Estructura del proyecto

```text
examen_practico/
├── init_ddd.sql
├── main.py
├── README.md
├── requirements.txt
├── src/
│   ├── shared/
│   │   ├── domain/
│   │   │   └── events.py
│   │   └── infrastructure/
│   │       └── database.py
│   ├── gestion_tramites/
│   │   ├── application/
│   │   │   └── use_cases.py
│   │   ├── domain/
│   │   │   ├── entities/
│   │   │   ├── repositories/
│   │   │   ├── services/
│   │   │   └── value_objects/
│   │   └── infrastructure/
│   │       ├── persistence/
│   │       │   ├── models_sql.py
│   │       │   └── repositories_impl.py
│   │       └── web/
│   │           └── routers.py
│   └── notificaciones/
│       ├── application/
│       │   └── handlers.py
│       └── infrastructure/
│           └── bus.py
└── docs/
	└── domain/
		└── lenguaje_ubicuo.md
```

---

## Como fluye el sistema

```mermaid
flowchart LR
	A[HTTP Request] --> B[Router DDD]
	B --> C[Use Case]
	C --> D[Domain Entities and Value Objects]
	C --> E[Repository Implementation]
	E --> F[(PostgreSQL)]
	D --> G[Domain Event]
	G --> H[Event Bus]
	H --> I[Notificaciones]
```

El router recibe la peticion, el caso de uso decide que hacer, el dominio valida las reglas y la infraestructura persiste los datos o despacha eventos.

---

## Que hace cada parte

### `main.py`

Es el punto de entrada de FastAPI. Solo inicializa la app, crea las tablas definidas en SQLAlchemy y registra el router principal del contexto `gestion_tramites`.

```python
from fastapi import FastAPI
from src.shared.infrastructure.database import engine, Base
from src.gestion_tramites.infrastructure.web.routers import router as ddd_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
	title="Sistema de Tramites Academicos - Diseno Guiado por el Dominio (DDD)",
	description="Implementacion con contextos acotados, agregados y shared kernel."
)

app.include_router(ddd_router)
```

### `src/shared`

Contiene los elementos compartidos por todos los contextos.

```python
# src/shared/domain/events.py
from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

@dataclass(frozen=True)
class TramiteAprobadoEvent:
	tramite_id: UUID
	estudiante_id: int
	fecha_ocurrencia: datetime = datetime.now()
```

```python
# src/shared/infrastructure/database.py
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
```

### `src/gestion_tramites/domain`

Aqui vive la logica mas importante del negocio.

```python
# entities/tramite.py
class Tramite:
	def aprobar(self):
		if self._estado == EstadoTramite.RECHAZADO:
			raise ValueError("Invariante rota: un tramite rechazado no puede ser aprobado.")
```

```python
# value_objects/value_objects.py
class EstadoTramite(str, Enum):
	PENDIENTE = "PENDIENTE"
	APROBADO = "APROBADO"
	RECHAZADO = "RECHAZADO"
```

```python
# services/politica_service.py
class PoliticaSaturacionService:
	def permite_creacion(self, estudiante_id: int) -> bool:
		return self._repository.contar_pendientes(estudiante_id) < 2
```

### `src/gestion_tramites/application`

Los casos de uso orquestan el negocio sin mezclarlo con HTTP ni con SQL.

```python
class CrearTramiteUseCase:
	def ejecutar(self, estudiante_id: int, tipo_str: str, motivo_str: str):
		if not self._politica.permite_creacion(estudiante_id):
			raise ValueError("El estudiante supera el limite de 2 tramites pendientes.")
```

```python
class AprobarTramiteUseCase:
	def ejecutar(self, tramite_id: str):
		tramite = self._repository.buscar_por_id(UUID(tramite_id))
		tramite.aprobar()
		self._repository.guardar(tramite)
```

### `src/gestion_tramites/infrastructure/persistence`

Esta capa habla con la base de datos.

```python
# models_sql.py
class TramiteSQL(Base):
	__tablename__ = "tramites_ddd"
```

```python
# repositories_impl.py
class PostgresTramiteRepository(TramiteRepository):
	def guardar(self, tramite: Tramite) -> None:
		...
```

### `src/gestion_tramites/infrastructure/web`

Define las rutas HTTP y conecta la API con los casos de uso.

```python
router = APIRouter(prefix="/ddd", tags=["Arquitectura Estricta - DDD"])

@router.post("/tramites/crear")
def crear_solicitud(...):
	...
```

### `src/notificaciones`

Simula el envio de notificaciones cuando ocurre un evento de dominio.

```python
class BusEventosLocal:
	def publicar(self, evento):
		if isinstance(evento, TramiteAprobadoEvent):
			NotificarEstudianteHandler.procesar(evento)
```

```python
class NotificarEstudianteHandler:
	@staticmethod
	def procesar(evento: TramiteAprobadoEvent):
		print("Notificacion enviada al estudiante")
```

---

## Lenguaje ubicuo y reglas del dominio

La documentacion del vocabulario del dominio se encuentra en:

```text
docs/domain/lenguaje_ubicuo.md
```

Eso ayuda a que los terminos del negocio se mantengan consistentes en el codigo y en la defensa academica.

---

## Base de datos

El script de inicializacion es `init_ddd.sql`.

```sql
CREATE TABLE tramites_ddd (
	id VARCHAR(36) PRIMARY KEY,
	estudiante_id INT NOT NULL,
	tipo VARCHAR(50) NOT NULL,
	motivo TEXT NOT NULL,
	estado VARCHAR(20) NOT NULL,
	fecha_creacion TIMESTAMP NOT NULL
);

CREATE TABLE historial_tramites (
	id VARCHAR(36) PRIMARY KEY,
	tramite_id VARCHAR(36) NOT NULL,
	estado_anterior VARCHAR(20),
	estado_nuevo VARCHAR(20) NOT NULL,
	fecha_cambio TIMESTAMP NOT NULL,
	FOREIGN KEY (tramite_id) REFERENCES tramites_ddd(id) ON DELETE CASCADE
);
```

---

## Variables de entorno

El proyecto necesita un archivo `.env` con la cadena de conexion.

```env
DATABASE_URL=postgresql+psycopg2://usuario:clave@localhost:5432/sistema_tramites
```

---

## Ejecucion

### 1. Crear y activar el entorno virtual

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 2. Instalar dependencias

```powershell
pip install -r requirements.txt
```

### 3. Cargar la base de datos

Ejecuta el script `init_ddd.sql` sobre PostgreSQL.

### 4. Iniciar el servidor

```powershell
uvicorn main:app --reload
```

### 5. Probar la API

```text
http://127.0.0.1:8000/docs
```

---

## Endpoints principales

```http
GET /
POST /ddd/tramites/crear
PUT /ddd/tramites/{tramite_id}/aprobar
```

---

## Resumen academico

Esta version mejora la separacion de responsabilidades, reduce el acoplamiento entre capas y permite explicar mejor el comportamiento del sistema desde la perspectiva del dominio.

La idea no es solo que funcione, sino que sea claro por que cada parte existe y que rol cumple dentro del modelo del negocio.
