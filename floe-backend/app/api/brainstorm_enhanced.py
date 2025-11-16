from fastapi import APIRouter, HTTPException, UploadFile, File
from fastapi.responses import StreamingResponse
from typing import Optional
from app.models.brainstorm import (
    BrainstormRequest, BrainstormResponse, CreativityModeInfo,
    IdeaRatingRequest, MindMapRequest, ProgressiveElaborationRequest,
    VoiceTranscriptRequest
)
from app.services.kimi_enhanced import EnhancedKimiClient
from app.services.rag_context import RAGContext
from app.services.session_manager import SessionManager
from app.services.creativity_modes import CreativityModes
from app.services.voice_handler import VoiceHandler
from app.services.agent_orchestrator import AgentOrchestrator
from app.services.idea_evolution import IdeaEvolution
from app.tools.miro import MiroIntegration

router = APIRouter()

# Initialize services
kimi = EnhancedKimiClient()
rag = RAGContext()
sessions = SessionManager()
voice = VoiceHandler()
orchestrator = AgentOrchestrator()
evolution = IdeaEvolution()
miro = MiroIntegration()

@router.post("/brainstorm", response_model=BrainstormResponse)
async def create_brainstorm(request: BrainstormRequest):
    """
    Enhanced brainstorming endpoint with all new features.

    Supports:
    - Creativity modes (balanced, divergent, scamper, etc.)
    - Web research integration
    - Agent collaboration (Aletheia, Mini-Flux, Persi)
    - Progressive elaboration
    - Voice input processing
    """
    try:
        # Process voice input if provided
        actual_prompt = request.prompt
        if request.is_voice_input and request.voice_transcript:
            actual_prompt = await voice.voice_brainstorm_prompt(
                request.voice_transcript,
                context=""
            )

        # Get relevant context from docs
        context = rag.get_context(actual_prompt)

        # Load conversation history if refining
        conversation_history = None
        if request.session_id:
            session = sessions.get_session(request.session_id)
            if session:
                conversation_history = []
                conversation_history.append({
                    "role": "user",
                    "content": session["prompt"]
                })
                conversation_history.append({
                    "role": "assistant",
                    "content": session["reasoning"]
                })
                for hist in session.get("conversation_history", []):
                    conversation_history.append({
                        "role": "user",
                        "content": hist["prompt"]
                    })
                    conversation_history.append({
                        "role": "assistant",
                        "content": hist["reasoning"]
                    })

        # Generate ideas with enhanced client
        result = await kimi.brainstorm_enhanced(
            prompt=actual_prompt,
            context=context,
            num_ideas=request.num_ideas,
            creativity_mode=request.creativity_mode,
            include_inspiration=request.include_inspiration,
            enable_web_research=request.enable_web_research,
            conversation_history=conversation_history
        )

        # Enrich ideas with agents if requested
        enrichments = []
        if any([request.enable_aletheia, request.enable_miniflux, request.enable_persi]):
            for idea in result["ideas"]:
                enrichment = await orchestrator.enrich_idea_with_agents(
                    idea,
                    enable_research=request.enable_aletheia,
                    enable_visual=request.enable_miniflux,
                    enable_planning=request.enable_persi
                )
                enrichments.append(enrichment)

        # Track idea evolution
        idea_ids = []
        parent_ids = []
        if request.session_id:
            session = sessions.get_session(request.session_id)
            if session and "idea_ids" in session:
                parent_ids = session["idea_ids"]

        for idea in result["ideas"]:
            idea_id = evolution.create_idea_node(
                idea_text=idea,
                session_id=request.session_id or "new",
                parent_ids=parent_ids,
                metadata={
                    "creativity_mode": request.creativity_mode,
                    "web_research": request.enable_web_research
                }
            )
            idea_ids.append(idea_id)

        # Save or update session
        if request.session_id and sessions.get_session(request.session_id):
            sessions.update_session(
                request.session_id,
                actual_prompt,
                result["ideas"],
                result["reasoning"]
            )
            # Update with idea_ids
            session = sessions.get_session(request.session_id)
            session["idea_ids"] = idea_ids
            sessions._save_session(request.session_id, session)
            session_id = request.session_id
        else:
            session_id = sessions.create_session(
                prompt=actual_prompt,
                ideas=result["ideas"],
                reasoning=result["reasoning"],
                cost=result["cost_estimate"],
                tokens=result["tokens_used"],
                model=result["model"]
            )
            # Add idea_ids to session
            session = sessions.get_session(session_id)
            session["idea_ids"] = idea_ids
            session["creativity_mode"] = request.creativity_mode
            sessions._save_session(session_id, session)

        return BrainstormResponse(
            session_id=session_id,
            ideas=result["ideas"],
            reasoning=result["reasoning"],
            cost_estimate=result["cost_estimate"],
            tokens_used=result["tokens_used"],
            model=result["model"],
            creativity_mode=request.creativity_mode,
            inspiration_used=result.get("inspiration_used"),
            enrichments=enrichments if enrichments else None,
            idea_ids=idea_ids,
            web_context=result.get("web_context")
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/progressive-brainstorm")
async def progressive_brainstorm(request: ProgressiveElaborationRequest):
    """
    Progressive elaboration workflow:
    1. Diverge (generate many ideas)
    2. Cluster (group by theme)
    3. Converge (refine best clusters)
    """
    try:
        result = await kimi.progressive_elaboration(
            prompt=request.prompt,
            diverge_count=request.diverge_count,
            converge_count=request.converge_count
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/creativity-modes")
async def list_creativity_modes():
    """List all available creativity modes."""
    return CreativityModes.list_modes()


@router.get("/warm-up")
async def get_warm_up_exercise():
    """Get a creative warm-up exercise to enter flow state."""
    return CreativityModes.generate_warm_up()


@router.get("/inspiration")
async def get_inspiration():
    """Get a random inspiration spark."""
    return {
        "inspiration": CreativityModes.get_inspiration_prompt()
    }


@router.post("/transcribe")
async def transcribe_audio(audio: UploadFile = File(...)):
    """
    Transcribe audio for stream of consciousness input.

    Upload audio file and get text transcript.
    """
    try:
        audio_data = await audio.read()
        transcript = await voice.transcribe_audio(audio_data)

        return {
            "transcript": transcript,
            "cleaned": voice.process_stream_of_consciousness(transcript)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/idea/rate")
async def rate_idea(request: IdeaRatingRequest):
    """Rate an idea and track implementation status."""
    try:
        evolution.update_idea_status(
            request.idea_id,
            rating=request.rating,
            implemented=request.implemented,
            notes=request.notes
        )
        return {"success": True, "idea_id": request.idea_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/idea/{idea_id}/lineage")
async def get_idea_lineage(idea_id: str):
    """Get complete lineage (ancestors and descendants) of an idea."""
    lineage = evolution.get_idea_lineage(idea_id)
    return lineage


@router.get("/evolution/graph")
async def get_evolution_graph(session_id: Optional[str] = None):
    """Get idea evolution graph for visualization."""
    return evolution.get_evolution_graph(session_id)


@router.get("/evolution/stats")
async def get_evolution_stats():
    """Get statistics about idea generation and implementation."""
    return evolution.get_idea_statistics()


@router.get("/evolution/top-rated")
async def get_top_rated_ideas(limit: int = 10):
    """Get highest rated ideas."""
    return evolution.get_top_rated_ideas(limit)


@router.get("/evolution/implemented")
async def get_implemented_ideas():
    """Get all implemented ideas."""
    return evolution.get_implemented_ideas()


@router.post("/mindmap/create")
async def create_mind_map(request: MindMapRequest):
    """Generate Miro mind map from brainstorm session."""
    try:
        session = sessions.get_session(request.session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Session not found")

        result = await miro.create_mind_map(
            session_data=session,
            board_name=request.board_name
        )

        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/agents/status")
async def get_agent_status():
    """Check which AetherPro agents are available for collaboration."""
    return orchestrator.get_agent_status()


# Add helper method to SessionManager
def _save_session(self, session_id: str, session_data: dict):
    """Helper to save session data."""
    from pathlib import Path
    import json
    session_file = Path(self.sessions_dir) / f"{session_id}.json"
    session_file.write_text(json.dumps(session_data, indent=2))

SessionManager._save_session = _save_session
