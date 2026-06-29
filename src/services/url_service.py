from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime, timezone
import string

from src.models.url import URL
from src.schemas.url import URLCreate
from src.utils.shortener import create_random_key

def is_valid_alias(alias: str) -> bool:
    """Check if alias contains only allowed characters (alphanumeric and dashes/underscores)"""
    allowed_chars = string.ascii_letters + string.digits + "-_"
    return all(c in allowed_chars for c in alias)

def create_short_url(db: Session, url_in: URLCreate) -> URL:
    """Create a new short URL"""
    if url_in.custom_alias:
        if not is_valid_alias(url_in.custom_alias):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Custom alias contains invalid characters. Use alphanumeric, dash, or underscore."
            )
        # Check if custom alias exists
        existing_url = db.query(URL).filter(URL.short_id == url_in.custom_alias).first()
        if existing_url:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Custom alias already in use"
            )
        short_id = url_in.custom_alias
    else:
        # Generate random short_id that doesn't exist
        for _ in range(10): # retry limit
            short_id = create_random_key()
            if not db.query(URL).filter(URL.short_id == short_id).first():
                break
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Could not generate unique short ID"
            )

    db_url = URL(
        original_url=str(url_in.original_url),
        short_id=short_id,
        custom_alias=url_in.custom_alias,
        expires_at=url_in.expires_at
    )
    
    db.add(db_url)
    db.commit()
    db.refresh(db_url)
    return db_url

def get_original_url(db: Session, short_id: str) -> str:
    """Retrieve original URL by short_id and increment click counter"""
    db_url = db.query(URL).filter(URL.short_id == short_id).first()
    
    if not db_url or not db_url.is_active:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="URL not found or inactive"
        )
        
    if db_url.expires_at and db_url.expires_at.replace(tzinfo=timezone.utc) < datetime.now(timezone.utc):
        # URL has expired
        db_url.is_active = False
        db.commit()
        raise HTTPException(
            status_code=status.HTTP_410_GONE,
            detail="URL has expired"
        )
        
    # Increment click counter
    db_url.clicks += 1
    db.commit()
    
    return db_url.original_url

def get_url_stats(db: Session, short_id: str) -> URL:
    """Retrieve statistics for a given short_id"""
    db_url = db.query(URL).filter(URL.short_id == short_id).first()
    
    if not db_url:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="URL not found"
        )
        
    return db_url
