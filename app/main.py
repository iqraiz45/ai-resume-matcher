from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from .config import Settings, get_settings
from .api.routes import router as api_router

def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="GenAI Resume & Job Matching Engine",
        description="A production-ready backend for resume and job description matching with AI feedback",
        version="1.0.0",
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json"
    )

    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, replace with specific origins
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include API routes
    app.include_router(api_router, prefix="/api")

    @app.get("/")
    async def root():
        """Root endpoint for health checks."""
        return {"status": "ok", "message": "GenAI Resume & Job Matching Engine is running"}

    @app.get("/api/health")
    async def health_check(settings: Settings = Depends(get_settings)):
        """Health check endpoint for monitoring."""
        return {
            "status": "healthy",
            "environment": settings.app_env,
            "debug": settings.debug,
        }

    return app

# Create the FastAPI application
app = create_app()

# This allows running with: uvicorn app.main:app --reload
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
