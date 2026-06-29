from pydantic import BaseModel, HttpUrl, Field, ConfigDict
from datetime import datetime
from typing import Optional

class URLBase(BaseModel):
    original_url: HttpUrl = Field(..., description="The original long URL to shorten")
    custom_alias: Optional[str] = Field(None, min_length=3, max_length=20, description="Optional custom short alias")
    expires_at: Optional[datetime] = Field(None, description="Optional expiration date for the short URL")

class URLCreate(URLBase):
    pass

class URLInfo(URLBase):
    id: int
    short_id: str
    created_at: datetime
    clicks: int
    is_active: bool
    
    model_config = ConfigDict(from_attributes=True)

class URLStats(BaseModel):
    short_id: str
    clicks: int
    created_at: datetime
    expires_at: Optional[datetime]
    is_active: bool
