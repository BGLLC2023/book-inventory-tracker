from pydantic import BaseModel
from datetime import datetime


class ChannelBase(BaseModel):
 
  name: str 

  is_active: bool

  
  



  class Config:
    from_attribute = True
  
  
class ChannelCreate(ChannelBase):
  name: str

  class Config:
    from_attribute = True



class ChannelUpdate(ChannelBase):

  name: str
  is_active: bool
  


class ChannelRead(ChannelBase):
 
  campaign_id: int  
 