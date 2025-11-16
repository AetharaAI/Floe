import json
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict
import uuid

class SessionManager:
    """Manage brainstorm session persistence."""

    def __init__(self, sessions_dir: str = "data/sessions"):
        self.sessions_dir = Path(sessions_dir)
        self.sessions_dir.mkdir(parents=True, exist_ok=True)

    def create_session(
        self,
        prompt: str,
        ideas: List[str],
        reasoning: str,
        cost: float,
        tokens: int,
        model: str
    ) -> str:
        """Save a new brainstorm session."""
        session_id = str(uuid.uuid4())

        session_data = {
            "session_id": session_id,
            "timestamp": datetime.utcnow().isoformat(),
            "prompt": prompt,
            "ideas": ideas,
            "reasoning": reasoning,
            "cost_estimate": cost,
            "tokens_used": tokens,
            "model": model,
            "conversation_history": []
        }

        session_file = self.sessions_dir / f"{session_id}.json"
        session_file.write_text(json.dumps(session_data, indent=2))

        return session_id

    def get_session(self, session_id: str) -> Optional[Dict]:
        """Load a session by ID."""
        session_file = self.sessions_dir / f"{session_id}.json"

        if not session_file.exists():
            return None

        return json.loads(session_file.read_text())

    def update_session(
        self,
        session_id: str,
        new_prompt: str,
        new_ideas: List[str],
        new_reasoning: str
    ):
        """Update session with refinement."""
        session = self.get_session(session_id)

        if not session:
            raise ValueError(f"Session {session_id} not found")

        # Append to conversation history
        session["conversation_history"].append({
            "prompt": new_prompt,
            "ideas": new_ideas,
            "reasoning": new_reasoning,
            "timestamp": datetime.utcnow().isoformat()
        })

        # Save updated session
        session_file = self.sessions_dir / f"{session_id}.json"
        session_file.write_text(json.dumps(session, indent=2))

    def list_sessions(self, limit: int = 20) -> List[Dict]:
        """Get recent sessions (most recent first)."""
        sessions = []

        for file in sorted(
            self.sessions_dir.glob("*.json"),
            key=lambda f: f.stat().st_mtime,
            reverse=True
        )[:limit]:
            session = json.loads(file.read_text())
            # Return summary only
            sessions.append({
                "session_id": session["session_id"],
                "timestamp": session["timestamp"],
                "prompt": session["prompt"],
                "num_ideas": len(session["ideas"])
            })

        return sessions
