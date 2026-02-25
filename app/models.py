from sqlalchemy import Column, Integer, String, Numeric
from app.database import Base

 # base tells that this class not normal but tell sqlalchemy recognize it as table
class Movie(Base): # ORM (Object Relational Mapping : Python object <-> Database row)
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    year =Column(Integer)
    rate = Column(Numeric(3, 1))


# Model = the database representaion of the entity (table).   