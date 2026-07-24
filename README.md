# TASK API 📝

API REST para gestión de tareas con autenticación de usuarios, construida con Flask y PostgreSQL.

## 🛠️ Tecnologías utilizadas

- **Python** + **Flask** — framework web
- **PostgreSQL** — base de datos
- **SQLAlchemy** — ORM
- **Flask-Migrate** — migraciones de base de datos
- **JWT** — autenticación con tokens
- **Bcrypt** — encriptación de contraseñas

## 📁 Estructura del proyecto
TASK-API/
├── src/
│   ├── database/
│   │   └── db_postgres.py
│   ├── models/
│   │   ├── UserModel.py
│   │   └── TaskModel.py
│   ├── routes/
│   │   ├── AuthRoutes.py
│   │   └── TaskRoutes.py
│   ├── services/
│   │   ├── AuthService.py
│   │   └── TaskService.py
│   └── utils/
│       └── Security.py
├── .env
├── config.py
├── index.py
└── requirements.txt


## ⚙️ Instalación

1. Clona el repositorio
```bash
git clone https://github.com/JohamyR/TASK-API.git
cd TASK-API
```

2. Crea y activa el entorno virtual
```bash
python -m venv venv
venv\Scripts\activate
```

3. Instala las dependencias
```bash
pip install -r requirements.txt
```

4. Crea el archivo `.env` con tus datos:

DATABASE_URL=postgresql://postgres:TU_CONTRASEÑA@localhost:5432/taskdb
SECRET_KEY=tu-clave-secreta

5. Crea la base de datos en PostgreSQL llamada `taskdb`

6. Ejecuta las migraciones
```bash
flask --app index.py db upgrade
```

7. Inicia el servidor
```bash
flask --app index.py run
```

## 🔐 Endpoints de autenticación

| Método |     Ruta           |    Descripción    |
|--------|--------------------|-------------------|
| POST   |`/api/auth/register`| Registrar usuario |
| POST   | `/api/auth/login`  | Iniciar sesión    |

## ✅ Endpoints de tareas (requieren token JWT)

| Método | Ruta              | Descripción              |
|--------|-------------------|--------------------------|
| GET    | `/api/tasks/`     | Listar todas las tareas  |
| POST   | `/api/tasks/`     | Crear nueva tarea        |
| GET    | `/api/tasks/{id}` | Ver detalle de una tarea |
| PUT    | `/api/tasks/{id}` | Actualizar tarea         |
| DELETE | `/api/tasks/{id}` | Eliminar tarea           |

## 🔑 Uso del token JWT

Después del login recibirás un token. Agrégalo en el header de cada petición con Postman o Thunder Client:

Authorization: Bearer TU_TOKEN

## 📌 Estados de una tarea
- `pendiente` — tarea recién creada
- `en proceso` — tarea en desarrollo
- `completado` — tarea finalizada

## 📌 Prioridades de una tarea
- `baja`
- `media`
- `alta`