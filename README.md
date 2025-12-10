# Proyecto API REST + Frontend en Flask

Este repositorio contiene dos proyectos complementarios:

- **flask_students_crud** → Backend REST en Flask + SQLite
- **flask_students_frontend** → Frontend en Flask + Jinja2 + TailwindCSS que consume la API REST

---

# 📌 1. Backend: `flask_students_crud`

Un sistema CRUD de estudiantes implementado con:

- Flask (API REST)
- SQLAlchemy (ORM)
- SQLite (base de datos local)
- Patrones de diseño:
  - Repository
  - Service Layer
  - Application Factory

## 🚀 Cómo ejecutar el backend

### 1. Entrar al directorio
```bash
cd flask_students_crud
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Ejecutar
```bash
python3 run.py
```

Backend disponible en:

```
http://127.0.0.1:5000/api/students
```

---

# 🧪 Endpoints principales

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/api/students` | Lista todos los estudiantes |
| POST | `/api/students` | Crea un estudiante |
| GET | `/api/students/<id>` | Obtiene un estudiante |
| PUT/PATCH | `/api/students/<id>` | Actualiza un estudiante |
| DELETE | `/api/students/<id>` | Elimina un estudiante |

---

# 📌 2. Frontend: `flask_students_frontend`

Aplicación Flask + Jinja2 + TailwindCSS que permite:

- Listar estudiantes
- Crear estudiantes
- Editar estudiantes
- Eliminar estudiantes

El frontend se comunica con el backend vía API REST usando `requests`.

## 🚀 Cómo ejecutar el frontend

### 1. Entrar al directorio
```bash
cd flask_students_frontend
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Ejecutar
```bash
python3 run.py
```

Frontend disponible en:

```
http://127.0.0.1:5001/
```

---

# 🎨 Tecnologías Frontend

- **Flask + Jinja2**
- **TailwindCSS (CDN)**
- HTML5 + Templates reutilizables
- Formularios estilizados y tabla responsive
- Consumo de APIs vía `requests`

---

# 📁 Estructura general

```
tutorial_apirest/
│
├── flask_students_crud/         → Backend API REST
│   ├── app/
│   ├── requirements.txt
│   └── run.py
│
└── flask_students_frontend/     → Frontend Flask + Tailwind
    ├── app/
    ├── templates/
    ├── static/
    ├── requirements.txt
    └── run.py
```

---

# 🔧 Notas importantes

1. El **backend debe estar corriendo antes** de iniciar el frontend.
2. El frontend apunta a:
   ```
   http://127.0.0.1:5000/api
   ```
   Puedes cambiarlo en `flask_students_frontend/app/config.py`.
3. Tailwind se carga por CDN, por lo tanto **no requiere NodeJS**.

---

# 📦 Futuras mejoras sugeridas

- Agregar paginación en el backend
- Autenticación JWT
- Docker Compose para orquestar backend + frontend
- Testing unitario (pytest)
- Integración HTMX para interacciones más dinámicas

---

# ✨ Autor
Proyecto tutorial para prácticas y fines educativos y de práctica en Python, Flask y Arquitectura REST.

