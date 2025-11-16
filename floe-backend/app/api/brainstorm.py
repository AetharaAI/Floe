from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from app.services.kimi_client import KimiClient
from app.services.rag_context import RAGContext
from app.services.session_manager import SessionManager

router = APIRouter()

# Initialize services
kimi = KimiClient()
rag = RAGContext()
sessions = SessionManager()

class BrainstormRequest(BaseModel):
    prompt: str = Field(..., min_length=10, max_length=500)
    num_ideas: int = Field(default=5, ge=3, le=10)
    session_id: Optional[str] = None

class BrainstormResponse(BaseModel):
    session_id: str
    ideas: List[str]
    reasoning: str
    cost_estimate: float
    tokens_used: int
    model: str

@router.post("/brainstorm", response_model=BrainstormResponse)
async def create_brainstorm(request: BrainstormRequest):
    """
    Generate creative ideas with Floe.

    If session_id provided, continues that conversation.
    Otherwise creates new session.
    """
    try:
        # Get relevant context from docs
        context = rag.get_context(request.prompt)

        # Load conversation history if refining
        conversation_history = None
        if request.session_id:
            session = sessions.get_session(request.session_id)
            if session:
                # Build message history for context
                conversation_history = []
                # Add original prompt
                conversation_history.append({
                    "role": "user",
                    "content": session["prompt"]
                })
                conversation_history.append({
                    "role": "assistant",
                    "content": session["reasoning"]
                })
                # Add refinements
                for hist in session.get("conversation_history", []):
                    conversation_history.append({
                        "role": "user",
                        "content": hist["prompt"]
                    })
                    conversation_history.append({
                        "role": "assistant",
                        "content": hist["reasoning"]
                    })

        # Generate ideas
        result = kimi.brainstorm(
            prompt=request.prompt,
            context=context,
            num_ideas=request.num_ideas,
            conversation_history=conversation_history
        )

        # Save or update session
        if request.session_id and sessions.get_session(request.session_id):
            sessions.update_session(
                request.session_id,
                request.prompt,
                result["ideas"],
                result["reasoning"]
            )
            session_id = request.session_id
        else:
            session_id = sessions.create_session(
                prompt=request.prompt,
                ideas=result["ideas"],
                reasoning=result["reasoning"],
                cost=result["cost_estimate"],
                tokens=result["tokens_used"],
                model=result["model"]
            )

        return BrainstormResponse(
            session_id=session_id,
            ideas=result["ideas"],
            reasoning=result["reasoning"],
            cost_estimate=result["cost_estimate"],
            tokens_used=result["tokens_used"],
            model=result["model"]
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/sessions")
async def list_sessions():
    """Get list of recent brainstorm sessions."""
    return sessions.list_sessions()

@router.get("/sessions/{session_id}")
async def get_session(session_id: str):
    """Get full session details."""
    session = sessions.get_session(session_id)

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    return session
