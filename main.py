from fastapi import FastAPI
import models
from database import engine

from routes import songs, playlist

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(songs.router)
app.include_router(playlist.router)