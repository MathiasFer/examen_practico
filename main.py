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

@app.post("/tramites/crear")
def crear_tramite(estudiante_id: int, tipo: str, motivo: str):
    # 1. Validación manual mezclada con la ruta
    if not tipo or tipo.upper() not in ["JUSTIFICACION", "REINGRESO"]:
        raise HTTPException(status_code=400, detail="Tipo de trámite inválido. Solo 'JUSTIFICACION' o 'REINGRESO'.")
    
    if len(motivo) < 10:
        raise HTTPException(status_code=400, detail="El motivo debe ser más descriptivo (mínimo 10 caracteres).")
        
    conn = obtener_conexion()
    if not conn:
        raise HTTPException(status_code=500, detail="No se pudo conectar a la base de datos")
        
    try:
        cur = conn.cursor()
        # 2. SQL Crudo directamente en la capa de presentación
        query = """
            INSERT INTO tramites (estudiante_id, tipo, motivo, estado) 
            VALUES (%s, %s, %s, 'PENDIENTE') 
            RETURNING id, estudiante_id, tipo, motivo, estado, fecha_creacion;
        """
        cur.execute(query, (estudiante_id, tipo.upper(), motivo))
        nuevo_tramite = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        
        # 3. Mapeo manual de la tupla de respuesta
        return {
            "id": nuevo_tramite[0],
            "estudiante_id": nuevo_tramite[1],
            "tipo": nuevo_tramite[2],
            "motivo": nuevo_tramite[3],
            "estado": nuevo_tramite[4],
            "fecha_creacion": str(nuevo_tramite[5])
        }
    except Exception as e:
        if conn:
            conn.close()
        raise HTTPException(status_code=500, detail=f"Error al insertar en la base de datos: {str(e)}")