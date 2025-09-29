# #1번
from fastapi import FastAPI
from database import Base, engine
# from starlette.middleware.sessions import SessionMiddleware
# import routers
#2번
from fastapi import HTTPException, status, Depends
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer
from datetime import timedelta, timezone, datetime
import jwt


# # 문제 1번
# Base.metadata.create_all(bind=engine)
# app = FastAPI()

# app.add_middleware(SessionMiddleware,secret_key = "session_secret")

# app.include_router(routers.router)



# 문제 2번
app = FastAPI()

class User(BaseModel):
    username: str
    password: str

SECRET_KEY="secret_key"
ALGORITHM = "HS256"
oauth_scheme=OAuth2PasswordBearer(tokenUrl="/login")

def create_token(data:dict, expire:timedelta|None=None)->str:
    payload=data.copy()
    exp=datetime.now(timezone.utc)+(expire or timedelta(minutes=60))
    payload['exp']=exp
    return jwt.encode(payload, SECRET_KEY, ALGORITHM)

def verify_token(token:str)->str:
    try:
        payload=jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username:str=payload
        if username is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid")
        return username
    except Exception:
        raise

@app.post('/login')
def create_user(user:User):
    if user.username == 'admin' and user.password == '1234':
        token=create_token(data={"username":user.username}, expire=timedelta(minutes=60))
    return {"token":token}

@app.get('/profile')
def verify(token:str):
    username=verify_token(token)
    return {'username':username, "message":"프로필 정보"}
