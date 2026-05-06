from fastapi import APIRouter, HTTPException, status
from sqlmodel import select
from app.database import SessionDep
from app.models import Campaign, CampaignCreate, CampaignRead, CampaignUpdate, Response

router = APIRouter(prefix="/campaigns", tags=["campaigns"])

@router.get("/", response_model=Response[list[CampaignRead]])
async def read_campaigns(session: SessionDep):
    """Retrieve all campaigns."""
    campaigns = session.exec(select(Campaign)).all()
    return {"data": campaigns}

@router.get("/{id}", response_model=Response[CampaignRead])
async def read_campaign(id: int, session: SessionDep):
    """Retrieve a specific campaign by ID."""
    campaign = session.get(Campaign, id)
    if not campaign:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Campaign not found")
    return {"data": campaign}

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=Response[CampaignRead])
async def create_campaign(campaign_in: CampaignCreate, session: SessionDep):
    """Create a new campaign."""
    # Convert the validation schema to a database model (ignores any manually injected ID)
    db_campaign = Campaign.model_validate(campaign_in)
    session.add(db_campaign)
    session.commit()
    session.refresh(db_campaign)
    return {"data": db_campaign}

@router.put("/{id}", response_model=Response[CampaignRead])
async def update_campaign(id: int, campaign_in: CampaignUpdate, session: SessionDep):
    """Update an existing campaign."""
    db_campaign = session.get(Campaign, id)
    if not db_campaign:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Campaign not found")
    
    campaign_data = campaign_in.model_dump(exclude_unset=True)
    for key, value in campaign_data.items():
        setattr(db_campaign, key, value)
        
    session.add(db_campaign)
    session.commit()
    session.refresh(db_campaign)
    return {"data": db_campaign}

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_campaign(id: int, session: SessionDep):
    """Delete a campaign."""
    db_campaign = session.get(Campaign, id)
    if not db_campaign:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Campaign not found")
    
    session.delete(db_campaign)
    session.commit()
    return None
