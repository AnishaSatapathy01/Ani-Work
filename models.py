from sqlalchemy import Column, Integer, String
from database import Base
from sqlalchemy import  ForeignKey
from sqlalchemy.orm import relationship



class Playlist(Base):

    __tablename__ = "playlists"

    id = Column(Integer, primary_key=True)
    name = Column(String(255))

    songs = relationship("Song", back_populates="playlist")



class Song(Base):

    __tablename__ = "songs"

    id = Column(Integer, primary_key=True)
    title = Column(String(255))
    artist = Column(String(255))
    duration = Column(Integer)

    playlist_id = Column(Integer, ForeignKey("playlists.id"))

    playlist = relationship("Playlist", back_populates="songs")
