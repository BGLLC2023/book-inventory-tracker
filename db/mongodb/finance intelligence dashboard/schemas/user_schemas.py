from pydantic import BaseModel


class UserBase(BaseModel):
  
  name: str
  email: str
 


  class Config:
    from_attributes = True
  
  
class UserCreate(UserBase):

  password: str
  class Config:
    from_attributes = True



  



class UserUpdate(UserBase):
  name: str
  email: str
  

  class Config:
    from_attributes = True


class UserRead(UserBase):
  id: int