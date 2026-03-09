from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import models, schemas
from database import SessionLocal

router = APIRouter(
    prefix="/playlists",
    tags=["Playlists"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_playlist(playlist: schemas.Playlist, db: Session = Depends(get_db)):

    new_playlist = models.Playlist(**playlist.model_dump())

    db.add(new_playlist)
    db.commit()
    db.refresh(new_playlist)

    return new_playlist


@router.get("/{playlist_id}", response_model=schemas.Playlist)
def get_playlist(playlist_id: int, db: Session = Depends(get_db)):

    playlist = db.query(models.Playlist).filter(
        models.Playlist.id == playlist_id
    ).first()

    return playlist


@router.delete("/{playlist_id}")
def delete_playlist(playlist_id: int, db: Session = Depends(get_db)):

    playlist = db.query(models.Playlist).filter(
        models.Playlist.id == playlist_id
    ).first()

    db.delete(playlist)
    db.commit()

    return {"message": "playlist deleted"}


@router.put("/{playlist_id}/add_song/{song_id}")
def add_song_to_playlist(playlist_id: int, song_id: int, db: Session = Depends(get_db)):

    song = db.query(models.Song).filter(models.Song.id == song_id).first()

    if song is None:
        return {"error": "song not found"}

    song.playlist_id = playlist_id

    db.commit()
    db.refresh(song)

    return song