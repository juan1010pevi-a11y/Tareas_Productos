# 🍺 BeerCraft — Proyecto FastAPI

Plataforma de club de cerveza artesanal con página de bienvenida y formulario de inscripción guardado en SQLite.

---

## 📁 Estructura del proyecto

```
beercraft/
├── main.py               ← App FastAPI (rutas + modelos DB)
├── requirements.txt      ← Dependencias
├── beercraft.db          ← Base de datos SQLite (se crea sola)
├── static/               ← Archivos estáticos (CSS, JS, imágenes)
└── templates/
    ├── base.html         ← Plantilla base (navbar, footer)
    ├── index.html        ← Página de bienvenida
    ├── inscripcion.html  ← Formulario de inscripción
    └── miembros.html     ← Lista de miembros registrados
```

---

## 🚀 Cómo correr el proyecto

### 1. Crear entorno virtual
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Correr el servidor
```bash
uvicorn main:app --reload
```

### 4. Abrir en el navegador
```
http://127.0.0.1:8000
```

---

## 🗄️ Base de datos

Se usa **SQLite** con **SQLAlchemy**. La base de datos `beercraft.db` se crea automáticamente al iniciar la app.

### Tabla `inscripciones`

| Campo   | Tipo    | Descripción                    |
|---------|---------|--------------------------------|
| id      | Integer | Clave primaria (autoincremental)|
| nombre  | String  | Nombre completo del usuario    |
| email   | String  | Email único                    |
| edad    | Integer | Edad (mínimo 18 años)          |
| estilo  | String  | Estilo de cerveza favorito     |
| fecha   | DateTime| Fecha de registro              |

---

## 🔗 Rutas disponibles

| Ruta          | Método | Descripción                        |
|---------------|--------|------------------------------------|
| `/`           | GET    | Página de bienvenida               |
| `/inscripcion`| GET    | Muestra el formulario              |
| `/inscripcion`| POST   | Procesa y guarda el registro en DB |
| `/miembros`   | GET    | Lista todos los miembros           |

---

## ✅ Funcionalidades

- ✅ Página de bienvenida con catálogo de productos
- ✅ Formulario de inscripción con validaciones
- ✅ Validación de edad mínima (18 años)
- ✅ Validación de email duplicado
- ✅ Guardado en base de datos SQLite
- ✅ Página de miembros registrados
- ✅ Diseño responsivo y fresco/juvenil
