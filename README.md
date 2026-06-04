# Sistema de Gestión de Trámites Estudiantiles 🎓

## Fase 1: Arquitectura de Código Espagueti (Spaghetti Code) 🍝

Esta rama corresponde a la implementación del Sistema de Gestión de Trámites Estudiantiles utilizando una arquitectura de Código Espagueti. El objetivo es evidenciar las limitaciones que aparecen cuando una aplicación crece sin una estructura clara, permitiendo posteriormente comparar esta solución con una arquitectura Monolítica por Capas y una implementación basada en Domain-Driven Design (DDD).

---

## Objetivo

Implementar una solución funcional donde la lógica de negocio, validaciones, acceso a datos y manejo de peticiones se encuentran altamente acoplados dentro de un mismo módulo.

---

## ¿Qué es el Código Espagueti?

El Código Espagueti es un antipatrón de desarrollo caracterizado por la ausencia de separación de responsabilidades. Los distintos componentes del sistema se encuentran mezclados dentro de los mismos archivos o funciones, dificultando el mantenimiento, las pruebas y la evolución del software.

```text
+-------------------------------------------------------------+
|                          main.py                            |
|                                                             |
|  [Petición HTTP]                                             |
|          ↓                                                   |
|  [Validaciones Manuales]                                     |
|          ↓                                                   |
|  [Reglas de Negocio]                                         |
|          ↓                                                   |
|  [Consultas SQL]                                             |
|          ↓                                                   |
|  [Base de Datos]                                             |
|                                                             |
|    Todo centralizado dentro de un único archivo             |
+-------------------------------------------------------------+
```

---

## Características de esta Implementación

### 1. Credenciales Hardcodeadas

La configuración de conexión a PostgreSQL se encuentra directamente en el código fuente:

```python
return psycopg2.connect(
    host="localhost",
    database="sistema_tramites",
    user="postgres",
    password="26092003Ma",
    port="5432"
)
```

**Problema:** Las credenciales quedan expuestas dentro del repositorio y no existe una separación entre configuración y código mediante variables de entorno.

---

### 2. Acceso Directo a la Base de Datos

Las consultas SQL están embebidas directamente dentro de los endpoints:

```python
cur.execute(
    "SELECT estado FROM tramites WHERE id = %s;",
    (tramite_id,)
)
```

```python
query_update = """
UPDATE tramites
SET estado = %s
WHERE id = %s
RETURNING id, estado;
"""
```

**Problema:** La lógica de persistencia se encuentra mezclada con la lógica de negocio y la capa de presentación.

---

### 3. Validaciones Mezcladas con la Capa HTTP

Las validaciones de entrada se realizan directamente dentro de las rutas:

```python
if not tipo or tipo.upper() not in ["JUSTIFICACION", "REINGRESO"]:
    raise HTTPException(...)
```

```python
if len(motivo) < 10:
    raise HTTPException(...)
```

**Problema:** Las reglas del sistema dependen directamente del framework web.

---

### 4. Lógica de Negocio Dentro de los Endpoints

Las reglas de negocio se implementan dentro de los controladores HTTP:

```python
if estado_actual == "RECHAZADO" and nuevo_estado == "APROBADO":
    raise HTTPException(
        status_code=400,
        detail="No se puede aprobar un trámite previamente rechazado."
    )
```

**Problema:** No existe una capa de dominio o servicios que encapsule las reglas del negocio.

---

### 5. Manejo Manual de Conexiones

Cada endpoint se encarga de abrir y cerrar conexiones:

```python
conn = obtener_conexion()
cur = conn.cursor()

# operaciones SQL

cur.close()
conn.close()
```

**Problema:** Existe duplicación de código y mayor probabilidad de errores en la gestión de recursos.

---

### 6. Mapeo Manual de Datos

La transformación de los resultados de la base de datos se realiza manualmente:

```python
return {
    "id": nuevo_tramite[0],
    "estudiante_id": nuevo_tramite[1],
    "tipo": nuevo_tramite[2],
    "motivo": nuevo_tramite[3],
    "estado": nuevo_tramite[4]
}
```

**Problema:** La estructura de datos queda acoplada al orden de las columnas retornadas por la consulta SQL.

---

## Limitaciones de la Arquitectura

- Alto acoplamiento entre componentes.
- Baja mantenibilidad.
- Difícil reutilización de código.
- Escalabilidad limitada.
- Mayor dificultad para realizar pruebas unitarias.
- Dependencia directa de FastAPI y PostgreSQL.
- Riesgo de exposición de información sensible.

---

## Estructura del Proyecto

```text
proyecto-arquitecturas/
│
├── init.sql
├── main.py
├── requirements.txt
└── README.md
```

---

## Funcionalidades Implementadas

- Crear trámites estudiantiles.
- Validar tipos de trámite.
- Consultar información almacenada.
- Actualizar estados de trámites.
- Aplicar reglas básicas de negocio.

---

## Conclusión

La implementación cumple los requisitos funcionales del sistema; sin embargo, presenta varios problemas de diseño derivados del alto acoplamiento y la ausencia de separación de responsabilidades. Esta versión servirá como punto de partida para comparar las mejoras obtenidas mediante una arquitectura Monolítica por Capas y posteriormente mediante un enfoque Domain-Driven Design (DDD).
