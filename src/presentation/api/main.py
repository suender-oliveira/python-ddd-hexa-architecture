from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .user_api import router as user_router


def create_app() -> FastAPI:
    """Create and configure FastAPI application."""
    app = FastAPI(
        title="DDD+Hexagonal Architecture Template",
        description="A Python template for Domain-Driven Design with Hexagonal Architecture",
        version="1.0.0"
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include routers
    app.include_router(user_router)
    
    @app.get("/")
    async def root():
        return {
            "message": "DDD+Hexagonal Architecture Template API",
            "version": "1.0.0",
            "docs": "/docs"
        }
    
    @app.get("/health")
    async def health_check():
        return {"status": "healthy"}
    
    return app


# Create app instance
app = create_app()