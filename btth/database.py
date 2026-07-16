from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "mysql+pymysql://root:hoanganh2007@localhost:3306/student_course.db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()

def handle_get_DB():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()