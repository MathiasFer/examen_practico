from fastapi import FastAPI, HTTPException
import psycopg2

app = FastAPI(title="Sistema de Trámites - Modo Espagueti")

# Conexión hardcodeada
def obtener_conexion():
    try:
        return psycopg2.connect(
            host="localhost",
            database="sistema_tramites",
            user="postgres",
            password="26092003Ma", #expongo mis credenciales :((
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
    # Validación manual
    if not tipo or tipo.upper() not in ["JUSTIFICACION", "REINGRESO"]:
        raise HTTPException(status_code=400, detail="Tipo de trámite inválido. Solo 'JUSTIFICACION' o 'REINGRESO'.")
    
    if len(motivo) < 10:
        raise HTTPException(status_code=400, detail="El motivo debe ser más descriptivo (mínimo 10 caracteres).")
        
    conn = obtener_conexion()
    if not conn:
        raise HTTPException(status_code=500, detail="No se pudo conectar a la base de datos")
        
    try:
        cur = conn.cursor()
        # SQL DIRECTO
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
        
        # Mapeo manual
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
    
@app.put("/tramites/{tramite_id}/estado")
def actualizar_estado_tramite(tramite_id: int, nuevo_estado: str):
    # Validación manual del estado de entrada
    nuevo_estado = nuevo_estado.upper()
    if nuevo_estado not in ["APROBADO", "RECHAZADO"]:
        raise HTTPException(status_code=400, detail="El estado solo puede ser 'APROBADO' o 'RECHAZADO'.")
    
    conn = obtener_conexion()
    if not conn:
        raise HTTPException(status_code=500, detail="No se pudo conectar a la base de datos")
        
    try:
        cur = conn.cursor()
        
        # Lógica de negocio mezclada
        cur.execute("SELECT estado FROM tramites WHERE id = %s;", (tramite_id,))
        resultado = cur.fetchone()
        
        if not resultado:
            raise HTTPException(status_code=404, detail="El trámite solicitado no existe.")
            
        estado_actual = resultado[0]
        
        # Regla de negocio inline
        if estado_actual == "RECHAZADO" and nuevo_estado == "APROBADO":
            raise HTTPException(status_code=400, detail="Regla de negocio rota: No se puede aprobar un trámite previamente rechazado.")
            
        # UPDATE SQL directo
        query_update = "UPDATE tramites SET estado = %s WHERE id = %s RETURNING id, estado;"
        cur.execute(query_update, (nuevo_estado, tramite_id))
        tramite_actualizado = cur.fetchone()
        conn.commit()
        
        cur.close()
        conn.close()
        
        return {
            "mensaje": "Estado del trámite actualizado con éxito",
            "tramite_id": tramite_actualizado[0],
            "nuevo_estado": tramite_actualizado[1]
        }
        
    except HTTPException as http_ex:
        if conn:
            conn.close()
        raise http_ex
    except Exception as e:
        if conn:
            conn.close()
        raise HTTPException(status_code=500, detail=f"Error en el servidor: {str(e)}")