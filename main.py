from fastapi import FastAPI, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
from models import Image
import requests, random

# Cria as tabelas (apenas se não existirem)
Base.metadata.create_all(bind=engine)

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Dependência para pegar a sessão
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Página inicial
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Rota de upload (busca imagem e salva)
@app.get("/upload")
def upload_image(db: Session = Depends(get_db)):
    img_id = random.randint(1, 1000)
    image_url = f"https://picsum.photos/id/{img_id}/400/300"
    tags = f"random, id_{img_id}"

    new_img = Image(url=image_url, tags=tags)
    db.add(new_img)
    db.commit()

    return RedirectResponse("/", status_code=303)

# Rota para listar imagens
@app.get("/list", response_class=HTMLResponse)
def list_images(request: Request, db: Session = Depends(get_db)):
    images = db.query(Image).all()
    return templates.TemplateResponse("list.html", {"request": request, "images": images})

# Rota para mostrar uma imagem
@app.get("/show/{image_id}", response_class=HTMLResponse)
def show_image(image_id: int, request: Request, db: Session = Depends(get_db)):
    img = db.query(Image).filter(Image.id == image_id).first()
    return templates.TemplateResponse("show.html", {"request": request, "img": img})
