from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import brainstorm
from app.config import settings

app = FastAPI(
    title=settings.app_name,
    description="AI-powered creative brainstorming for the AetherPro ecosystem",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(brainstorm.router, prefix="/api", tags=["brainstorm"])

@app.get("/")
def root():
    return {
        "message": "Floe API - Creative Brainstorm Agent",
        "status": "online",
        "powered_by": "Kimi K2-Thinking"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
