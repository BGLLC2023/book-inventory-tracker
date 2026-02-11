from pydantic import BaseModel
from datetime import datetime


class CampaignBase(BaseModel):

  name: str

  start_date: datetime
  end_date: datetime
  



  class Config:
    from_attribute = True
  
  
class CampaignCreate(CampaignBase):
  name: str
  start_date: datetime
  end_date: datetime

  class Config:
    from_attribute = True



class CampaignUpdate(CampaignBase):

  name: str
  start_date: datetime
  end_date: datetime


class CampaignRead(CampaignBase):
  id: int
  owner_id: int

  pass