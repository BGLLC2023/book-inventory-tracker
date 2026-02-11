from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession 
from sqlalchemy import select
from models.models import( 
     Campaign,
     AccessToken, 
     User)
from database.db import get_async_session
from fastapi.security import OAuth2PasswordBearer
from schemas.campaign_schema import CampaignRead, CampaignCreate, CampaignUpdate
from datetime import datetime, timezone

from routes.auth_handler import oauth2_scheme
from security.tokens import get_user_token



router = APIRouter()

#gets users campaigns
@router.get('/campaigns', response_model=list[CampaignRead])
async def get_campaigns(token: str = Depends(oauth2_scheme), session: AsyncSession = Depends(get_async_session)):
    

    user_id = await get_user_token(session, token)

    campaign_query = select(Campaign).where(Campaign.owner_id == user_id)
    campaign_result = await session.execute(campaign_query)
    campaigns = campaign_result.scalars().all()

    return campaigns



#creates a new campaign for the authenticated user

@router.post('/campaigns', response_model=CampaignRead, status_code=status.HTTP_201_CREATED)
async def create_campaign(campaign: CampaignCreate, token: str = Depends(oauth2_scheme), session: AsyncSession = Depends(get_async_session)):
    user_id = await get_user_token(session, token)

    user_query = select(User).where(User.id == user_id)
    user_result = await session.execute(user_query)
    user: User | None = user_result.scalar_one_or_none()

    new_campaign = Campaign(
       
        **campaign.model_dump(exclude={'owner_id'}),
        owner=user
          
        
    )

    session.add(new_campaign)
    await session.commit()
    await session.refresh(new_campaign)

    return new_campaign






async def get_user_campaigns(campaign_name: str,  session: AsyncSession, token):
    '''this function returns the campaign for the authenticated user based on campaign name'''
    token_query = select(AccessToken).where(
    AccessToken.access_token == token,
    AccessToken.expiration_date >= datetime.now(tz=timezone.utc)
  )

    token_result = await session.execute(token_query)

    access_token = token_result.scalar_one_or_none()

    if access_token is None:
      raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    
    user = access_token.user 
    

    # Fetch the campaign by name and owner_id
    campaign_query = select(Campaign).where(
      Campaign.name == campaign_name,
      Campaign.owner_id == user.id
    )

    campaign_result = await session.execute(campaign_query)

    campaign: Campaign | None = campaign_result.scalar_one_or_none()
    if campaign is None:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Campaign not found")
    return campaign



@router.patch('/campaigns/{campaign_name}', response_model=CampaignRead)
async def update_campaign(campaign_name: str,campaign_update: CampaignUpdate,token = Depends(oauth2_scheme), session: AsyncSession = Depends(get_async_session)):

  campaign: Campaign | None = await get_user_campaigns(campaign_name, session, token)
  
  for field, value in campaign_update.model_dump(exclude_unset=True).items():
    setattr(campaign, field, value)

  await session.commit()
  await session.refresh(campaign)

  



  

 

 
  


  return campaign_update
  



    