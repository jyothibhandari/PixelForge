from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from backend.database import SessionLocal, engine
from backend.models import Base
from backend.routes import generate, presets, gallery, budget, edit
from backend.services.preset_service import create_default_presets
from prometheus_fastapi_instrumentator import Instrumentator

# Create database tables
Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Run startup tasks before the application starts."""

    db = SessionLocal()
    try:
        create_default_presets(db)
    finally:
        db.close()

    yield

    # Run shutdown tasks here if needed.


# Create FastAPI application
app = FastAPI(
    title="PixelForge",
    version="1.0.0",
    description="Pixel Forge backend",
    lifespan=lifespan,
)

# Register API routers
app.include_router(generate.router)
app.include_router(presets.router)
app.include_router(gallery.router)
app.include_router(budget.router)
app.include_router(edit.router)

# Serve uploaded files
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


@app.get("/")
def root():
    """Root endpoint."""
    return {"message": "PixelForge API is running"}


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "healthy"}


Instrumentator().instrument(app).expose(app)
