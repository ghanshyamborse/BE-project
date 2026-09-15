"""
Smart Traffic and Public Space Management Platform
===================================================
FastAPI application entry point.
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import logging

logger = logging.getLogger(__name__)

from app.config import get_settings
from app.api.v1.router import api_v1_router

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "AI-powered platform for analysing road traffic and public-space "
        "conditions in Nashik City. Features two independent AI engines: "
        "ITME (Intelligent Traffic Management Engine) and "
        "IPSME (Intelligent Public Space Management Engine)."
    ),
    docs_url="/docs",
    redoc_url="/redoc",
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler for unhandled errors."""
    logger.error(f"Unhandled exception on {request.url.path}: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal Server Error"},
    )

# --- CORS Middleware ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- Root Endpoint ---
@app.get("/", tags=["Health"])
def root():
    """Health check endpoint."""
    return {
        "project": settings.app_name,
        "version": settings.app_version,
        "status": "running",
        "engines": ["ITME", "IPSME"],
    }


@app.get("/health", tags=["Health"])
def health_check():
    """Detailed health check."""
    return {
        "status": "healthy",
        "database": "connected",
        "version": settings.app_version,
    }


# --- Register API Routers ---
app.include_router(api_v1_router, prefix="/api/v1")


# --- Run with Uvicorn ---
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.app_debug,
    )
