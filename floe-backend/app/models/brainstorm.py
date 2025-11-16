from pydantic import BaseModel, Field
from typing import List, Optional, Dict

class BrainstormRequest(BaseModel):
    """Enhanced brainstorm request with all new features."""
    prompt: str = Field(..., min_length=10, max_length=1000)
    num_ideas: int = Field(default=5, ge=3, le=20)
    session_id: Optional[str] = None

    # Creativity modes
    creativity_mode: str = Field(default="balanced")
    include_inspiration: bool = Field(default=True)

    # Web research integration
    enable_web_research: bool = Field(default=True)
    research_depth: str = Field(default="quick")  # quick or deep

    # Agent collaboration
    enable_aletheia: bool = Field(default=False)
    enable_miniflux: bool = Field(default=False)
    enable_persi: bool = Field(default=False)

    # Progressive elaboration
    workflow_mode: str = Field(default="standard")  # standard, rapid_fire, deep_dive, progressive

    # Voice input
    is_voice_input: bool = Field(default=False)
    voice_transcript: Optional[str] = None


class IdeaEnrichment(BaseModel):
    """Enrichment data from web research and agent collaboration."""
    research_results: Optional[List[Dict]] = None
    validation_report: Optional[Dict] = None
    aletheia_research: Optional[Dict] = None
    miniflux_visual: Optional[str] = None
    persi_plan: Optional[Dict] = None
    analogies: Optional[List[Dict]] = None


class BrainstormResponse(BaseModel):
    """Enhanced brainstorm response with all enrichments."""
    session_id: str
    ideas: List[str]
    reasoning: str
    cost_estimate: float
    tokens_used: int
    model: str

    # New fields
    creativity_mode: str
    inspiration_used: Optional[str] = None
    enrichments: Optional[List[IdeaEnrichment]] = None
    idea_ids: Optional[List[str]] = None  # For evolution tracking
    web_context: Optional[str] = None
    miro_board_url: Optional[str] = None


class VoiceTranscriptRequest(BaseModel):
    """Request for voice transcription."""
    audio_format: str = Field(default="wav")
    language: str = Field(default="en")


class CreativityModeInfo(BaseModel):
    """Information about a creativity mode."""
    id: str
    name: str
    description: str
    temperature: float
    best_for: str


class IdeaRatingRequest(BaseModel):
    """Rate an idea in the evolution tracker."""
    idea_id: str
    rating: int = Field(..., ge=1, le=5)
    notes: Optional[str] = None
    implemented: Optional[bool] = None


class MindMapRequest(BaseModel):
    """Request to generate Miro mind map."""
    session_id: str
    board_name: Optional[str] = None
    include_reasoning: bool = Field(default=False)


class ProgressiveElaborationRequest(BaseModel):
    """Request for progressive elaboration workflow."""
    prompt: str
    diverge_count: int = Field(default=20, ge=10, le=50)
    converge_count: int = Field(default=5, ge=3, le=10)
    enable_clustering: bool = Field(default=True)
