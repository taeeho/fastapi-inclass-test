# model, schema
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from pydantic import BaseModel, Field


class Game(Base):
    __tablename__ = "Game"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    title = Column(String(100), nullable=False)
    genre = Column(String(20), nullable=False)
    year = Column(Integer, nullable=False)


class GameReview (Base):
    __tablename__ = "GameReview"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    game_id = Column(Integer, ForeignKey("Game.id"), nullable=False)
    content = Column(String(300), nullable=False)
    rating = Column(Integer, nullable=False)
    
    relationship("Game", back_populates="GameReview", cascade="all")




class GameCreate(BaseModel):
    title: str = Field(...)
    genre: str = Field(...)
    year: int = Field(...)

class ReviewCreate(BaseModel):
    content: str = Field(...)
    rating : int = Field(..., ge=1, le=5)    