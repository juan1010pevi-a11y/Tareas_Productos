from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from datetime import datetime

# ─── Base de datos ───────────────────────────────────────────────
DATABASE_URL = "sqlite:///./beercraft.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ─── Modelo ──────────────────────────────────────────────────────
class Inscripcion(Base):
    __tablename__ = "inscripciones"

    id        = Column(Integer, primary_key=True, index=True)
    nombre    = Column(String(100), nullable=False)
    email     = Column(String(150), nullable=False, unique=True)
    edad      = Column(Integer, nullable=False)
    estilo    = Column(String(100))          # estilo de cerveza favorito
    fecha     = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

# ─── App ─────────────────────────────────────────────────────────
app = FastAPI(title="BeerCraft")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Dependencia de DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ─── Rutas ───────────────────────────────────────────────────────
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/inscripcion", response_class=HTMLResponse)
def inscripcion_form(request: Request, exito: bool = False, error: str = ""):
    return templates.TemplateResponse(
        "inscripcion.html",
        {"request": request, "exito": exito, "error": error}
    )

@app.post("/inscripcion")
def inscripcion_post(
    request: Request,
    nombre: str = Form(...),
    email:  str = Form(...),
    edad:   int = Form(...),
    estilo: str = Form(""),
    db: Session = Depends(get_db)
):
    # Validar edad mínima
    if edad < 18:
        return templates.TemplateResponse(
            "inscripcion.html",
            {"request": request, "exito": False,
             "error": "Debes tener al menos 18 años para registrarte."}
        )
    # Verificar email duplicado
    existe = db.query(Inscripcion).filter(Inscripcion.email == email).first()
    if existe:
        return templates.TemplateResponse(
            "inscripcion.html",
            {"request": request, "exito": False,
             "error": "Este correo ya está registrado."}
        )
    nuevo = Inscripcion(nombre=nombre, email=email, edad=edad, estilo=estilo)
    db.add(nuevo)
    db.commit()
    return RedirectResponse(url="/inscripcion?exito=true", status_code=303)

@app.get("/miembros", response_class=HTMLResponse)
def miembros(request: Request, db: Session = Depends(get_db)):
    lista = db.query(Inscripcion).order_by(Inscripcion.fecha.desc()).all()
    return templates.TemplateResponse("miembros.html", {"request": request, "miembros": lista})
