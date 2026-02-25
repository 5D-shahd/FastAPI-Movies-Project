from sqlalchemy.orm import Session
from app.models import Movie
from app import schemas

def create_movie(movie: schemas.MovieCreate, db: Session):
    db_movie = Movie(**movie.model_dump()) # dumps the model into dicionary. (**) unpacks a dictionary into keyword arguments.
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie

# read all
def get_movies(db: Session):
    return db.query(Movie).all()

# read one
def get_movie(db: Session, movie_id: int):
    # first here means first result or none
    return db.query(Movie).filter(Movie.id == movie_id).first()

def update_movie(db: Session, movie_id: int, movie_update: schemas.MovieUpdate):
    movie = db.query(Movie).filter(Movie.id == movie_id).first()

    if not movie:
        return None
    
    # exclude_unset don't take the unprovided fields (it excludes them)
    for key, value in movie_update.model_dump(exclude_unset=True).items(): # items give key and value
        # same as for key, value in dictionary.items(), which loops in field user sent
        setattr(movie, key, value) # set attribute dynamically

    db.commit()
    db.refresh(movie)
    return movie

def delete_movie(db: Session,  movie_id: int):
    movie = db.query(Movie).filter(Movie.id == movie_id).first()

    if not movie:
        return None
    
    db.delete(movie)
    db.commit()
    return {"message": "Movie deleted successfully"}