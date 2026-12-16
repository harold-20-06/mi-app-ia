# Progreso

## Semana 1 — Python básico + conexión PostgreSQL

### 1. Fundamentos
- [X] Variables y asignación
- [X] Tipos de datos: int, float, str, bool, None
- [X] Conversión de tipos (int(), str(), float())
- [X] Operadores aritméticos (+, -, *, /, //, %, **)
- [X] Operadores de comparación (==, !=, <, >, <=, >=)
- [X] Operadores lógicos (and, or, not)

### 2. Entrada y salida
- [X] print() y f-strings
- [X] input()

### 3. Estructuras de control
- [X] if / elif / else
- [X] for y range()
- [X] while
- [X] break, continue
- [ ] pass

### 4. Estructuras de datos
- [X] Listas: crear, indexar, slicing
- [X] Listas: métodos (append, extend, remove, pop, sort, len)
- [X] Diccionarios: crear, acceder, agregar
- [ ] Diccionarios: recorrer (keys, values, items), get()
- [ ] Tuplas: crear, desempaquetar
- [ ] Conjuntos (set): operaciones básicas
- [ ] Comprensión de listas y diccionarios

### 5. Funciones
- [X] def, parámetros, return
- [X] Parámetros por defecto
- [ ] *args y **kwargs (básico)
- [ ] Funciones lambda (reconocerlas)
- [ ] Ámbito de variables (local vs global)

### 6. Strings
- [X] Métodos: split, strip, join, lower, upper, replace
- [ ] Métodos: find, startswith, endswith
- [X] Formateo con f-strings
- [X] Recorrer un string

### 7. Archivos
- [X] open() con with
- [X] Modos: "r", "w", "a"
- [X] Leer líneas, escribir líneas
- [X] Manejo de errores básico (try / except)

### 8. Clases y objetos
- [X] class, __init__, self
- [X] Métodos de instancia
- [X] Atributos de clase vs instancia
- [ ] Herencia básica (reconocerla)

### 9. Módulos y paquetes
- [X] import, from ... import
- [ ] Crear tu propio módulo
- [ ] if __name__ == "__main__":

### 10. Entorno y herramientas
- [X] Entorno virtual (python3 -m venv venv)
- [X] Activar entorno (source venv/bin/activate)
- [X] pip install y pip freeze
- [ ] Variables de entorno con python-dotenv

### 11. Errores y excepciones
- [X] try / except / finally
- [X] Excepciones comunes (ValueError, KeyError, TypeError)
- [ ] raise

### 12. Conexión a PostgreSQL
- [X] psycopg2.connect()
- [ ] cursor(), execute(), fetchall(), fetchone()
- [ ] commit() y close()
- [ ] Consultas parametrizadas (%s)

---

## Semana 2 — LLM + FastAPI
- [ ] Obtener API Key de Gemini
- [ ] Llamar a Gemini desde Python con requests
- [ ] Montar FastAPI con /salud y /preguntar
- [ ] Probar con Postman/curl
- [ ] Manejar errores (timeout, 429)
- [ ] Guardar API Key en .env

## Semana 3 — Router SQL vs LLM
- [ ] Reglas simples para decidir SQL o LLM
- [ ] Rama SQL: generar SQL, ejecutar, devolver
- [ ] Rama LLM: armar prompt, llamar, devolver
- [ ] Probar ambos caminos con preguntas reales

## Semana 4 — pgvector + embeddings
- [ ] Instalar pgvector
- [ ] Crear tabla con columna vector
- [ ] Generar embeddings con Gemini
- [ ] Insertar texto + vector
- [ ] Búsqueda por similitud (<=>)

## Semana 5 — RAG completo
- [ ] Pregunta → embedding → buscar en pgvector
- [ ] Armar prompt con fragmentos
- [ ] Llamar a Gemini
- [ ] Integrar en el router (rama ambigua)
- [ ] Probar con preguntas reales

## Semana 6 — Docker + cierre
- [ ] Dockerfile para FastAPI
- [ ] docker build y docker run
- [ ] README con instrucciones
- [ ] Subir a GitHub (sin .env)
- [ ] Repaso y ajustes

