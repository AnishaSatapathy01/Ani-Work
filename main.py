from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session


import models, schemas
from database import SessionLocal
from database import engine


models.Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE
@app.post("/songs")
def create_song(song: schemas.Song, db: Session = Depends(get_db)):
    new_song = models.Song(**song.dict())
    db.add(new_song)
    db.commit()
    db.refresh(new_song)
    return new_song


# READ
@app.get("/songs")
def get_songs(db: Session = Depends(get_db)):
    return db.query(models.Song).all()


# UPDATE
@app.put("/songs/{song_id}")
def update_song(song_id: int, song: schemas.Song, db: Session = Depends(get_db)):
    db_song = db.query(models.Song).filter(models.Song.id == song_id).first()

    db_song.title = song.title
    db_song.artist = song.artist
    db_song.duration = song.duration

    db.commit()
    return db_song


# DELETE
@app.delete("/songs/{song_id}")
def delete_song(song_id: int, db: Session = Depends(get_db)):
    db_song = db.query(models.Song).filter(models.Song.id == song_id).first()
    db.delete(db_song)
    db.commit()
    return {"message": "song deleted"}

@app.post("/playlists")
def create_playlist(playlist: schemas.Playlist, db: Session = Depends(get_db)):
    new_playlist = models.Playlist(**playlist.dict())
    db.add(new_playlist)
    db.commit()
    db.refresh(new_playlist)
    return new_playlist
    
@app.get("/playlists/{playlist_id}", response_model=schemas.Playlist)
def get_playlist(playlist_id: int, db: Session = Depends(get_db)):

    playlist = db.query(models.Playlist).filter(
        models.Playlist.id == playlist_id
    ).first()

    return playlist

@app.get("/playlists/{playlist_id}")
def get_playlist(playlist_id: int, db: Session = Depends(get_db)):

    playlist = db.query(models.Playlist).filter(
        models.Playlist.id == playlist_id
    ).first()

    return playlist

@app.delete("/playlists/{playlist_id}")
def delete_playlist(playlist_id: int, db: Session = Depends(get_db)):
    playlist = db.query(models.Playlist).filter(models.Playlist.id == playlist_id).first()
    db.delete(playlist)
    db.commit()
    return {"message": "playlist deleted"}
@app.put("/playlists/{playlist_id}/add_song/{song_id}")
def add_song_to_playlist(playlist_id: int, song_id: int, db: Session = Depends(get_db)):

    song = db.query(models.Song).filter(models.Song.id == song_id).first()

    if song is None:
        return {"error": "song not found"}

    song.playlist_id = playlist_id

    db.commit()
    db.refresh(song)

    return song
