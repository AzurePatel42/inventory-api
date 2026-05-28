from fastapi import FastAPI
from app.database import Base, engine
from app.routers import items

# Create the FastAPI app
app = FastAPI(title="Inventory API", version="1.0.0")

# Create database tables
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(items.router, prefix="/api/v1")


@app.get("/health")
def health_check():
    return {"status": "ok"}
