from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base

DB_USER = 'root'
DB_PASSWORD = 'gkxogh11%40'
DB_NAME = 'exam'
DATABASE_URL = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@127.0.0.1:3306/{DB_NAME}"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()