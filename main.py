from fastapi import FastAPI, HTTPException
import psycopg2

app = FastAPI(title="Sistema de Trámites - Modo Espagueti")

# Conexión hardcodeada directamente en el archivo principal
def obtener_conexion():
    try:
        return psycopg2.connect(
            host="localhost",
            database="sistema_tramites",
            user="postgres",
            password="26092003Ma",
            port="5432"
        )
    except Exception as e:
        print(f"Error de conexión: {e}")
        return None

@app.get("/")
def inicio():
    return {"mensaje": "Servidor corriendo en modo espagueti"}