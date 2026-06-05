from fastapi import FastAPI
from src.shared.infrastructure.database import engine, Base
from src.gestion_tramites.infrastructure.web.routers import router as ddd_router

# Inicialización automática de las nuevas tablas mapeadas en el Shared Kernel
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sistema de Trámites Académicos - Diseño Guiado por el Dominio (DDD)",
    description="Implementación estricta con Contextos Acotados, Agregados y Shared Kernel."
)

app.include_router(ddd_router)

@app.get("/")
def check_system():
    return {"mensaje": "Núcleo DDD operativo y desacoplado"}