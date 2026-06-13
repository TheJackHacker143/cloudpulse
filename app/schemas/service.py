from pydantic import BaseModel, HttpUrl
from datetime import datetime
from typing import Optional


class ServiceCreate(BaseModel):
    name: str
    url: str
    description: Optional[str] = None


class ServiceUpdate(BaseModel):
    name: Optional[str] = None
    url: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class ServiceResponse(BaseModel):
    id: int
    name: str
    url: str
    description: Optional[str]
    is_active: bool
    owner_id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
