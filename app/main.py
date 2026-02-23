"""
Cookie Corner - AI-Powered Shopping Assistant
Main FastAPI Application Entry Point
"""

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path

from app.core.config import settings
from app.core.logging import get_logger
from app.api.v1.router import api_router

logger = get_logger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    description="AI-powered conversational commerce platform for Cookie Corner",
    version=settings.app_version,
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Get the app directory
APP_DIR = Path(__file__).parent

# Mount static files
app.mount(
    "/static",
    StaticFiles(directory=APP_DIR / "web" / "static"),
    name="static"
)

# Setup templates
templates = Jinja2Templates(directory=APP_DIR / "web" / "templates")

# Include API router
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def home(request: Request):
    """Render the main chat interface"""
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "app": settings.app_name,
        "version": settings.app_version
    }


@app.on_event("startup")
async def startup_event():
    """Application startup tasks"""
    logger.info(f"Starting {settings.app_name} v{settings.app_version}")
    logger.info(f"Debug mode: {settings.debug}")
    logger.info(f"OpenAI Model: {settings.model_name}")
    
    # Validate OpenAI API key
    if not settings.openai_api_key:
        logger.warning("OpenAI API key not configured! Chat functionality will not work.")
    else:
        logger.info("OpenAI API key configured")


@app.on_event("shutdown")
async def shutdown_event():
    """Application shutdown tasks"""
    logger.info(f"Shutting down {settings.app_name}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
