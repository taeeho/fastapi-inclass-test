from fastapi import APIRouter, Depends, Path, Query, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.future import select
from models import GameCreate, ReviewCreate, Game, GameReview
from database import get_db

router = APIRouter(prefix='/games', tags=['Q1'])

# post
@router.post("/")
def create_game(game:GameCreate, db:Session = Depends(get_db)):
    exist = db.execute(select(Game).filter(Game.title == game.title)).scalars().first()
    if exist:
      raise HTTPException(status_code=404, detail='이미 존재하는 타이틀입니다')
    new_game = Game(**game.model_dump())
    db.add(new_game)
    db.commit()
    db.refresh(new_game)
    return new_game

# get
@router.get("/")
def get_games(db:Session = Depends(get_db)):
    all_game = db.execute(select(Game)).scalars().all()
    return all_game

@router.get("/{game_id}")
def get_game(game_id : int=Path(..., ge=1), db:Session = Depends(get_db)):
   game_info = db.execute(select(Game).filter(Game.id == game_id)).scalars().first()
   if not game_info:
      raise HTTPException(status_code=404, detail = "게임이 존재 하지 않습니다")
   return game_info


# review post
@router.post("/{game_id}")
def create_review(review:ReviewCreate, game_id:int=Path(..., ge=1), reviews: int = Query(..., ge=1,le=5), db:Session = Depends(get_db)):
    new_review = Game(**review.model_dump())
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review


# game delete
@router.delete("/{game_id}")
def delete_game(game_id: int=Path(..., ge=1), db:Session = Depends(get_db)):
    game = db.execute(select(Game).filter(Game.id == game_id)).scalars().first()
    if not game:
      raise HTTPException(status_code=404, detail="게임이 존재 하지 않습니다")
    db.delete(game)
    db.commit()
    return {"msg":f"{game_id}가 성공적으로 삭제 되었습니다"}