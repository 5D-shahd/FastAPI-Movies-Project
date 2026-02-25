from pydantic import BaseModel
from typing import Optional

# schema for reading a movie
# BaseModel for validation layer,  it talks to API requests and responses (convert object to JSON)
class MovieRead(BaseModel):
    id: int
    title: str
    year: Optional[int] = None
    rate: Optional[float] = None

    class Config: # database return object and Pydantic expect dictionary
        # here it tells pydantic the data is ORM object, and it should read attributes instead of expection dictionary.
        orm_mode = True # orm_mode is defined by Pydantic

# schema for creating a movie
class MovieCreate(BaseModel):
    title: str
    year: Optional[int] = None
    rate: Optional[float] = None

# schema for updating a movie
class MovieUpdate(BaseModel):
    title: Optional[str] = None
    year: Optional[int] = None
    rate: Optional[float] = None