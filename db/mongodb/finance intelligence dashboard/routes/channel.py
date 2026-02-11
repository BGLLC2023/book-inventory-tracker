from fastapi import APIRouter, HTTPException, status, Depends

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.models import Channel, Campaign, AccessToken
from database.db import get_async_session
from routes.auth_handler import oauth2_scheme
from schemas.channel_schema import ChannelCreate, ChannelUpdate, ChannelRead
from security.tokens import get_user_token
from routes.campaign import get_user_campaigns




router = APIRouter()



## here i want to add create channel endpoint based on campaign name (google,facebook, twitter)
@router.post('/channels/{campaign_name}', response_model=ChannelRead, status_code=status.HTTP_201_CREATED)
async def create_channel(
    campaign_name: str,
    channel_create: ChannelCreate,
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session)
):
  #get target campaign to add channel
  campaign = await get_user_campaigns(campaign_name, session, token) 

  #add channel to campaign

  new_channel = Channel(
    **channel_create.model_dump(exclude={'performance_logs', 'campaign_id'}),
    campaign=campaign
  )


  session.add(new_channel)
  await session.commit()
  await session.refresh(new_channel)

  return new_channel

@router.patch('/channels/{channel_name}', response_model=ChannelRead, status_code=status.HTTP_200_OK)
async def update_channel(channel_name: str, channel_update: ChannelUpdate, token: str = Depends(oauth2_scheme), session: AsyncSession = Depends(get_async_session)):
    #get target channel to update
    channel_query = select(Channel).where(Channel.name == channel_name)
    channel_result = await session.execute(channel_query)
    channel: Channel | None = channel_result.scalar_one_or_none()

    if channel is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Channel not found")

    #update channel fields
    for key, value in channel_update.model_dump(exclude_unset=True).items():
        setattr(channel, key, value)

    session.add(channel)
    await session.commit()
    await session.refresh(channel)

    return channel

@router.get('/channels/{campaign_name}', response_model=list[ChannelRead], status_code=status.HTTP_200_OK)
async def get_channels(
    campaign_name: str,
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session)
):
  #get target campaign to add channel
  campaign = await get_user_campaigns(campaign_name, session, token) 

  return campaign.channels



#add is_active = True or False to the channel table using alembic 

## here i want to add a update channle endpoint based on campaign id




#here i want to add get summary endpoint



