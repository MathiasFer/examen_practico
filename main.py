from fastapi import FastAPI
from src.controllers.controllers import router as tramites_router

app = FastAPI(title="Sistema de Trámites - Monolítico por Capas")

# Incluimos las rutas de la capa de presentación
app.include_router(tramites_router)

@app.get("/")
def inicio():
    return {"mensaje": "Servidor corriendo en arquitectura por capas técnica"}