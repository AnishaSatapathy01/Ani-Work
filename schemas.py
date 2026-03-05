from pydantic import BaseModel

class Song(BaseModel):
    title: str
    artist: str
    duration: float
    class Config:
        from_attributes = True


class Playlist(BaseModel):
    id: int
    name: str

    songs : list[Song] =[]
    class Config:
        from_attributes = True