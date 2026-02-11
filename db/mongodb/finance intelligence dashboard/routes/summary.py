from fastapi import (
    APIRouter, 
    Depends, 
    HTTPException, 
    status
)
from sqlalchemy.ext.asyncio import AsyncSession 
from models.models import (
  Channel, 
  PerformanceLog,
  

  Campaign,
  User,
  AccessToken)
from schemas.campaign_schema import (
  CampaignRead
)
from schemas.performancelog_schema import (
  PerformanceLogCreate,
  PerformanceLogRead,
  PerformanceLogUpdate

)
from routes.auth_handler import oauth2_scheme
from database.db import get_async_session
from sqlalchemy import select
from datetime import datetime, timezone
from routes.campaign import get_user_campaigns
#thos route file is for summary related endpoints
from routes.auth_handler import oauth2_scheme


router = APIRouter()

# post performance logs
@router.post('/summary/{campaign_name}/{channel_name}',response_model=PerformanceLogRead ,status_code=status.HTTP_201_CREATED)
async def post_performance_log(
    campaign_name: str,
    channel_name: str,
    performance_log_create: PerformanceLogCreate,
    session: AsyncSession = Depends(get_async_session),
    token: str = Depends(oauth2_scheme),
):
  
  #get user campaign
  campaign = await get_user_campaigns(campaign_name, session, token)

  #get user channel where channel name and campaign name match
  print('this is the',campaign.id)
  channel_query = select(Channel).where(
    Channel.name == channel_name,
    Channel.campaign_id == campaign.id
  )

  channel_result = await session.execute(channel_query)


  channel: Channel | None = channel_result.scalars().first()
  print(channel)

  if channel is None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Channel not found")
  
  new_performance_log = PerformanceLog(**performance_log_create.model_dump(exclude={'id','channel_id'}), channel=channel)

  session.add(new_performance_log)
  await session.commit()
  await session.refresh(new_performance_log)

  return new_performance_log



# get summary data for a channel
@router.get('/summary/{campaign_name}/{channel_name}', response_model=list[PerformanceLogRead], status_code=status.HTTP_200_OK)
async def get_performance_logs(
    campaign_name: str,
    channel_name: str,
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session)
):
  campaign = await get_user_campaigns(campaign_name, session, token)


  channel_query = select(Channel).where(
    Channel.name == channel_name,
    Channel.campaign_id == campaign.id)
  channel_result = await session.execute(channel_query)
  channel: Channel | None = channel_result.scalar_one_or_none()

  if channel is None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Channel not found")
  
  performance_query = select(PerformanceLog).where(PerformanceLog.channel_id == channel_name)
  performance_result = await session.execute(performance_query)
  performance_logs = performance_result.scalars().all()

  print(performance_logs)

  return performance_logs


# update
@router.patch('/summary/{campaign_name}/{channel_name}', response_model=PerformanceLogRead, status_code=status.HTTP_200_OK)
async def update_performance_log(
    campaign_name: str,
    channel_name: str,
    performance_log_update: PerformanceLogUpdate,
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session)
):

 
  channel_query = select(Channel).where(Channel.name == channel_name)
  channel_result = await session.execute(channel_query)
  channel: Channel | None = channel_result.scalar_one_or_none()
  print('this is the channel', channel)

  if channel is None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Channel not found")
  
  performance_query = select(PerformanceLog).where(PerformanceLog.channel_id == channel.name)
  performance_result = await session.execute(performance_query)
  performance_log: PerformanceLog | None = performance_result.scalar_one_or_none()

  if performance_log is None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Performance log not found")

  for key, value in performance_log_update.model_dump(exclude_unset=True).items():
    setattr(performance_log, key, value)

  session.add(performance_log)
  await session.commit()
  await session.refresh(performance_log)

  return performance_log