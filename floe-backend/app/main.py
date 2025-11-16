from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import brainstorm
from app.api import brainstorm_enhanced
from app.config import settings

app = FastAPI(
    title=settings.app_name,
    description="AI-powered creative brainstorming with flow-state thinking for the AetherPro ecosystem",
    version="2.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(brainstorm.router, prefix="/api/v1", tags=["brainstorm-v1"])
app.include_router(brainstorm_enhanced.router, prefix="/api/v2", tags=["brainstorm-v2-enhanced"])

@app.get("/")
def root():
    return {
        "message": "Floe API - Creative Brainstorm Agent",
        "version": "2.0.0",
        "status": "online",
        "powered_by": "Kimi K2-Thinking + MiniMax Voice",
        "features": [
            "9 creativity modes (SCAMPER, lateral thinking, etc.)",
            "Stream of consciousness voice input",
            "Web research integration (Tavily)",
            "Agent collaboration (Aletheia, Mini-Flux, Persi)",
            "Progressive elaboration workflow",
            "Idea evolution tracking",
            "Miro mind map generation"
        ],
        "endpoints": {
            "v1": "/api/v1 (original brainstorm)",
            "v2": "/api/v2 (enhanced with all new features)"
        }
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/features")
def features():
    return {
        "creativity_modes": "/api/v2/creativity-modes",
        "warm_up": "/api/v2/warm-up",
        "inspiration": "/api/v2/inspiration",
        "progressive_brainstorm": "/api/v2/progressive-brainstorm",
        "voice_transcribe": "/api/v2/transcribe",
        "idea_evolution": "/api/v2/evolution/graph",
        "mind_map": "/api/v2/mindmap/create",
        "agent_status": "/api/v2/agents/status"
    }
