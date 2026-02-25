from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker 
from dotenv import load_dotenv
import os

# 1: read from .env file the url 
load_dotenv()

# 2: we get the url by the function and store it in the variable
DATABASE_URL = os.getenv("database_URL")

# 3: creates connection engine for PostgresSQL
engine = create_engine(DATABASE_URL, echo=True) # echo=True for debug logs

# 4: base class to define tables / models
Base = declarative_base()

# 5: creating factory to produce database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 6: Dependency function to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally: 
        db.close()