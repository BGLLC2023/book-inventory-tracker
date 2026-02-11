from pydantic import BaseModel, Field
from datetime import datetime




class Author(BaseModel):
  author: str
  #allows classes to have dot notation such as Author.author
  class Config:
    from_attributes = True

  


class BookCreate(BaseModel):
  
  title: str
  genre: str
  author_name: str
  published_year: datetime = Field(default_factory=datetime.now)



  ## 
  class Config:
    from_attributes  = True

class BookPartialUpdate(BaseModel):
  
  genre: str
  author_name: str
 



  ## 
  class Config:
    from_attributes  = True

class BookRead(BookCreate):
  book_id:int

  class Config:
    from_attributes  = True
  

