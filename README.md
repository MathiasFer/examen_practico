# Sistema de Gestión de Trámites Estudiantiles

## Fase 2: Arquitectura por Capas

Este proyecto presenta la evolución del sistema desde una versión inicial tipo espagueti hacia una arquitectura por capas más clara, mantenible y adecuada para una entrega académica.

La versión actual separa responsabilidades en módulos distintos para que cada parte del sistema tenga una función concreta.

---

## ¿Qué mejoró respecto a la versión anterior?

En la etapa anterior, la lógica estaba concentrada en un solo archivo principal. Eso provocaba código difícil de leer, validaciones mezcladas con consultas SQL y credenciales expuestas directamente en el controlador.

Ahora el proyecto está organizado así:

```text
examen_practico/
├── main.py
├── init.sql
├── requirements.txt
├── README.md
└── src/
    ├── config/
    │   └── database.py
    ├── controllers/
    │   └── controllers.py
    ├── models/
    │   └── models.py
    └── services/
        └── services.py
```

La separación reduce el acoplamiento y hace más fácil probar y mantener el sistema.

---

## Arquitectura actual

### Capa de configuración

La conexión a la base de datos se centraliza en `src/config/database.py`.

```python
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
```

### Capa de modelos

Los modelos representan las tablas de la base de datos.

```python
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from src.config.database import Base

class TramiteModel(Base):
    __tablename__ = "tramites"

    id = Column(Integer, primary_key=True, index=True)
    estudiante_id = Column(Integer, nullable=False)
    tipo = Column(String(50), nullable=False)
    motivo = Column(Text, nullable=False)
    estado = Column(String(20), default="PENDIENTE")
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now())
```

### Capa de servicios

Aquí vive la lógica de negocio.

```python
class TramiteService:
    @staticmethod
    def crear_tramite(db, estudiante_id: int, tipo: str, motivo: str):
        if not tipo or tipo.upper() not in ["JUSTIFICACION", "REINGRESO"]:
            raise HTTPException(status_code=400, detail="Tipo inválido. Solo 'JUSTIFICACION' o 'REINGRESO'.")

        if len(motivo) < 10:
            raise HTTPException(status_code=400, detail="El motivo debe tener mínimo 10 caracteres.")
```

### Capa de controladores

El router recibe la petición HTTP y delega el trabajo al servicio.

```python
router = APIRouter(prefix="/tramites", tags=["Trámites"])

@router.post("/crear")
def crear(estudiante_id: int, tipo: str, motivo: str, db: Session = Depends(get_db)):
    return TramiteService.crear_tramite(db, estudiante_id, tipo, motivo)
```

### Punto de entrada

`main.py` solo inicializa FastAPI e incluye el router.

```python
from fastapi import FastAPI
from src.controllers.controllers import router as tramites_router

app = FastAPI(title="Sistema de Trámites - Monolítico por Capas")
app.include_router(tramites_router)
```

---

## Problemas del diseño anterior

La versión espagueti tenía varios problemas académicamente relevantes:

```python
return psycopg2.connect(
    host="localhost",
    database="sistema_tramites",
    user="postgres",
    password="...",
    port="5432"
)
```

```python
cur.execute("SELECT estado FROM tramites WHERE id = %s;", (tramite_id,))
cur.execute("UPDATE tramites SET estado = %s WHERE id = %s RETURNING id, estado;", (nuevo_estado, tramite_id))
```

```python
if estado_actual == "RECHAZADO" and nuevo_estado == "APROBADO":
    raise HTTPException(status_code=400, detail="No se puede aprobar un trámite rechazado.")
```

Los puntos débiles principales eran:

```text
- credenciales hardcodeadas
- SQL crudo dentro del endpoint
- validaciones y persistencia mezcladas
- poca reutilización
- pruebas más difíciles de mantener
```

---

## Mejoras actuales

```text
- configuración centralizada con .env
- acceso a datos por SQLAlchemy
- lógica de negocio separada en services
- endpoints más limpios en controllers
- modelo de datos explícito en models
```

Esto hace que el sistema sea más claro para explicar en una defensa académica y más ordenado para seguir creciendo.

---

## Tecnologías utilizadas

```text
Python 3.12
FastAPI 0.111.0
Uvicorn 0.30.1
SQLAlchemy 2.0
psycopg2-binary 2.9.9
python-dotenv
PostgreSQL
```

---

## Variables de entorno

El proyecto usa un archivo `.env` para la cadena de conexión y un `.env.example` como plantilla.

```env
DATABASE_URL=postgresql+psycopg2://postgres:tu_clave@localhost:5432/sistema_tramites
```

```env
DATABASE_URL=postgresql+psycopg2://usuario:clave@localhost:5432/sistema_tramites
```

El archivo `.env` puede mantenerse solo para uso local o académico, pero no debe subirse al repositorio. El archivo `.env.example` sí puede compartirse como referencia.

---

## Ejecución del proyecto

### 1. Crear y activar el entorno virtual

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 2. Instalar dependencias

```powershell
pip install -r requirements.txt
```

### 3. Preparar la base de datos

```sql
CREATE TABLE tramites (
    id SERIAL PRIMARY KEY,
    estudiante_id INT NOT NULL,
    tipo VARCHAR(50) NOT NULL,
    motivo TEXT NOT NULL,
    estado VARCHAR(20) DEFAULT 'PENDIENTE',
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 4. Ejecutar el servidor

```powershell
uvicorn main:app --reload
```

### 5. Probar la API

```text
http://127.0.0.1:8000/docs
```

---

## Rutas disponibles

```http
GET /
POST /tramites/crear
PUT /tramites/{tramite_id}/estado
```

---

## Nota académica

Aunque el archivo `.env` haya sido incluido en el commit como visualización académica, en un proyecto real debe permanecer fuera del control de versiones.
