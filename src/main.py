from fastapi import FastAPI, Depends, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import os

from src.core.config import settings
from src.api.routes import router as api_router
from src.database.database import Base, engine, get_db
from src.services import url_service

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    description="Modern URL Shortener with Analytics",
    docs_url=f"{settings.API_V1_STR}/docs",
    redoc_url=f"{settings.API_V1_STR}/redoc"
)

# Ensure static directory exists
os.makedirs("src/static/css", exist_ok=True)
os.makedirs("src/static/js", exist_ok=True)
os.makedirs("src/templates", exist_ok=True)

app.mount("/static", StaticFiles(directory="src/static"), name="static")

templates = Jinja2Templates(directory="src/templates")

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/", response_class=HTMLResponse, summary="Home Page")
def read_root(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html", context={"project_name": settings.PROJECT_NAME}
    )

@app.get("/stats/{short_id}", response_class=HTMLResponse, summary="URL Statistics Page")
def stats_page(request: Request, short_id: str, db: Session = Depends(get_db)):
    """
    Renders the statistics page for a specific shortened URL.
    """
    stats = url_service.get_url_stats(db, short_id)
    return templates.TemplateResponse(
        request=request, 
        name="stats.html", 
        context={"project_name": settings.PROJECT_NAME, "stats": stats, "base_url": request.base_url}
    )

@app.get("/{short_id}", summary="Redirect to Original URL")
def redirect_to_url(short_id: str, db: Session = Depends(get_db)):
    """
    Redirects the short URL to the original long URL and increments the click counter.
    """
    original_url = url_service.get_original_url(db, short_id)
    return RedirectResponse(url=original_url)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=settings.DEBUG)
