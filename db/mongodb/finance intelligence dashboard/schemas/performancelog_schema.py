from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional


class PerformanceLogBase(BaseModel):
    """
    Base Pydantic model for PerformanceLog data.
    Use this for creation, response, and general validation.
    """
    
    date: datetime = Field(..., description="Date of the performance data")
    impressions: int = Field(..., ge=0, description="Number of impressions")
    clicks: int = Field(..., ge=0, description="Number of clicks")
    conversions: int = Field(..., ge=0, description="Number of conversions")
    cost: int = Field(..., ge=0, description="Cost in smallest currency unit (e.g. cents)")
    
 


    class Config:
        from_attributes = True      
       


class PerformanceLogCreate(PerformanceLogBase):
    pass
  



class PerformanceLogRead(PerformanceLogBase):
    """
    Full response model including the auto-generated ID
    """
    id: int = Field(..., description="Unique identifier of the performance log")
    channel_id: str = Field(..., description="Identifier of the associated channel")
    channel_name: str = Field(..., description="Name of the associated channel")    
    

    class Config:
        from_attributes = True


class PerformanceLogUpdate(PerformanceLogBase):
    """
    Partial update model - all fields optional
    """

    date: Optional[datetime] = None
    impressions: Optional[int] = Field(None, ge=0)
    clicks: Optional[int] = Field(None, ge=0)
    conversions: Optional[int] = Field(None, ge=0)
    cost: Optional[int] = Field(None, ge=0)

   