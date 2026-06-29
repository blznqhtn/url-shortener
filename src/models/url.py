from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from src.database.database import Base

class URL(Base):
    __tablename__ = "urls"

    id = Column(Integer, primary_key=True, index=True)
    original_url = Column(String, index=True, nullable=False)
    short_id = Column(String, unique=True, index=True, nullable=False)
    
    # Optional fields for user input
    custom_alias = Column(String, unique=True, index=True, nullable=True)
    
    # Metadata and statistics
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    expires_at = Column(DateTime, nullable=True) # If null, it never expires
    clicks = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
