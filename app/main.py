from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import Optional
import os
from app.database import engine, get_db, Base
from app.models import Painting
from app.utils import save_uploaded_file, delete_image_file, create_sample_paintings
from app.gallery import get_home_page, templates
from fastapi import Request

Base.metadata.create_all(bind=engine)

create_sample_paintings()

app = FastAPI(title="Картинная галерея", description="Веб-приложение для управления галереей картин")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAINTINGS_DIR = os.path.join(BASE_DIR, "paintings")

app.mount("/static/images", StaticFiles(directory=PAINTINGS_DIR), name="images")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Главная страница галереи"""
    return get_home_page(request)

@app.get("/api/paintings")
async def get_all_paintings(db: Session = Depends(get_db)):
    """Получить список всех картин"""
    paintings = db.query(Painting).order_by(Painting.created_at.desc()).all()
    return [
        {
            "id": p.id,
            "title": p.title,
            "artist": p.artist,
            "year": p.year,
            "description": p.description,
            "image_filename": p.image_filename,
            "image_url": f"/static/images/{p.image_filename}",
            "created_at": p.created_at
        }
        for p in paintings
    ]

@app.get("/api/paintings/{painting_id}")
async def get_painting(painting_id: int, db: Session = Depends(get_db)):
    """Получить информацию о конкретной картине"""
    painting = db.query(Painting).filter(Painting.id == painting_id).first()
    if not painting:
        raise HTTPException(status_code=404, detail="Картина не найдена")
    return {
        "id": painting.id,
        "title": painting.title,
        "artist": painting.artist,
        "year": painting.year,
        "description": painting.description,
        "image_filename": painting.image_filename,
        "image_url": f"/static/images/{painting.image_filename}",
        "created_at": painting.created_at
    }

@app.post("/api/paintings")
async def create_painting(
    title: str = Form(...),
    artist: str = Form(...),
    year: Optional[int] = Form(None),
    description: Optional[str] = Form(None),
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not image.content_type.startswith('image/'):
        raise HTTPException(status_code=400, detail="Файл должен быть изображением")
    
    filename = save_uploaded_file(image)
    
    painting = Painting(
        title=title,
        artist=artist,
        year=year if year else None,
        description=description,
        image_filename=filename
    )
    
    db.add(painting)
    db.commit()
    db.refresh(painting)
    
    return {
        "id": painting.id,
        "title": painting.title,
        "artist": painting.artist,
        "year": painting.year,
        "description": painting.description,
        "image_filename": painting.image_filename,
        "image_url": f"/static/images/{painting.image_filename}",
        "created_at": painting.created_at
    }

@app.put("/api/paintings/{painting_id}")
async def update_painting(
    painting_id: int,
    title: Optional[str] = Form(None),
    artist: Optional[str] = Form(None),
    year: Optional[int] = Form(None),
    description: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    painting = db.query(Painting).filter(Painting.id == painting_id).first()
    if not painting:
        raise HTTPException(status_code=404, detail="Картина не найдена")
    
    if title:
        painting.title = title
    if artist:
        painting.artist = artist
    if year is not None:
        painting.year = year
    if description is not None:
        painting.description = description
    
    db.commit()
    db.refresh(painting)
    
    return {
        "id": painting.id,
        "title": painting.title,
        "artist": painting.artist,
        "year": painting.year,
        "description": painting.description,
        "image_filename": painting.image_filename,
        "image_url": f"/static/images/{painting.image_filename}",
        "created_at": painting.created_at
    }

@app.delete("/api/paintings/{painting_id}")
async def delete_painting(painting_id: int, db: Session = Depends(get_db)):
    painting = db.query(Painting).filter(Painting.id == painting_id).first()
    if not painting:
        raise HTTPException(status_code=404, detail="Картина не найдена")
    
    delete_image_file(painting.image_filename)
    
    db.delete(painting)
    db.commit()
    
    return {"message": "Картина успешно удалена", "id": painting_id}

@app.get("/api/stats")
async def get_gallery_stats(db: Session = Depends(get_db)):
    total_paintings = db.query(Painting).count()
    total_artists = db.query(Painting.artist).distinct().count()
    
    oldest = db.query(Painting).filter(Painting.year.isnot(None)).order_by(Painting.year).first()
    newest = db.query(Painting).filter(Painting.year.isnot(None)).order_by(Painting.year.desc()).first()
    
    return {
        "total_paintings": total_paintings,
        "total_artists": total_artists,
        "oldest_year": oldest.year if oldest else None,
        "newest_year": newest.year if newest else None
    }