from sqlmodel import SQLModel, Field
from pydantic import BaseModel
from datetime import datetime, timezone
from typing import TypeVar, Generic, Optional

# --- Generic Response Model ---
T = TypeVar("T")

class Response(BaseModel, Generic[T]):
    data: T

# --- Database Models (SQLModel) ---
class CampaignBase(SQLModel):
    name: str = Field(index=True)
    due_date: Optional[datetime] = Field(default=None, index=True)

class Campaign(CampaignBase, table=True):
    campaign_id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), nullable=True, index=True)

# --- DTOs (Data Transfer Objects) for API Validation ---
class CampaignCreate(CampaignBase):
    pass

class CampaignRead(CampaignBase):
    campaign_id: int
    created_at: datetime

class CampaignUpdate(SQLModel):
    name: Optional[str] = None
    due_date: Optional[datetime] = None
