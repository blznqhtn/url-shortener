from fastapi import APIRouter, Depends, Request, HTTPException
from sqlalchemy.orm import Session
from src.database.database import get_db
from src.schemas.url import URLCreate, URLInfo, URLStats
from src.services import url_service
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="src/templates")

@router.post("/shorten", response_model=URLInfo, summary="Create Short URL")
def create_short_url(url_in: URLCreate, db: Session = Depends(get_db)):
    """
    Creates a shortened URL. Optionally accepts a custom alias and an expiration date.
    """
    return url_service.create_short_url(db, url_in)

@router.get("/stats/{short_id}", response_model=URLStats, summary="Get URL Statistics")
def get_url_stats(short_id: str, db: Session = Depends(get_db)):
    """
    Retrieves click statistics and details for a given short URL.
    """
    return url_service.get_url_stats(db, short_id)
