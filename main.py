from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import engine, get_db
from app.models import Base, Movie
from app import schemas
from app import crud

app = FastAPI()

# this only create the table if not exsists, if yes nothing change
Base.metadata.create_all(bind=engine) 


@app.post("/movies/", response_model=schemas.MovieRead)
def create_movie(movie: schemas.MovieCreate, db: Session = Depends(get_db)):
    return crud.create_movie(movie, db)


@app.get("/movies/", response_model=list[schemas.MovieRead])
def read_movies(db: Session = Depends(get_db)):
    return crud.get_movies(db)

@app.get("/movies/{movie_id}", response_model= schemas.MovieRead)
def read_movie(movie_id: int, db: Session = Depends(get_db)):
    return crud.get_movie(db, movie_id)

@app.put("/movies/{movie_id}", response_model=schemas.MovieRead)
def update_movie(movie_id: int, movie_update: schemas.MovieUpdate, db: Session = Depends(get_db)):
    return crud.update_movie(db, movie_id, movie_update)

@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    return crud.delete_movie(db, movie_id)