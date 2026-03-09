from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import models, schemas
from database import SessionLocal

router = APIRouter(
    prefix="/songs",
    tags=["Songs"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE
@router.post("/")
def create_song(song: schemas.Song, db: Session = Depends(get_db)):
    new_song = models.Song(**song.dict())
    db.add(new_song)
    db.commit()
    db.refresh(new_song)
    return new_song


# READ
@router.get("/")
def get_songs(db: Session = Depends(get_db)):
    return db.query(models.Song).all()


# UPDATE
@router.put("/{song_id}")
def update_song(song_id: int, song: schemas.Song, db: Session = Depends(get_db)):

    db_song = db.query(models.Song).filter(models.Song.id == song_id).first()

    db_song.title = song.title
    db_song.artist = song.artist
    db_song.duration = song.duration

    db.commit()
    db.refresh(db_song)

    return db_song


# DELETE
@router.delete("/{song_id}")
def delete_song(song_id: int, db: Session = Depends(get_db)):

    db_song = db.query(models.Song).filter(models.Song.id == song_id).first()

    db.delete(db_song)
    db.commit()

    return {"message": "song deleted"}