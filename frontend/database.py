from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://ardistic:(ArEh04)@localhost:5432/telusko"
engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def session():
    return SessionLocal()