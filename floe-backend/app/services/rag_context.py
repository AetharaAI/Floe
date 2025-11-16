from pathlib import Path
from typing import List, Tuple

class RAGContext:
    """Simple keyword-based RAG for MVP. Upgrade to vector search later."""

    def __init__(self, docs_dir: str = "data/aetherpro_docs"):
        self.docs_dir = Path(docs_dir)
        self.docs = self._load_docs()

    def _load_docs(self) -> dict:
        """Load all markdown docs into memory."""
        docs = {}

        if not self.docs_dir.exists():
            print(f"Warning: {self.docs_dir} not found. Creating directory...")
            self.docs_dir.mkdir(parents=True, exist_ok=True)
            return docs

        for file in self.docs_dir.glob("**/*.md"):
            docs[file.stem] = file.read_text(encoding='utf-8')

        print(f"Loaded {len(docs)} documentation files")
        return docs

    def get_context(self, query: str, top_k: int = 3) -> str:
        """
        Retrieve relevant docs based on keyword matching.

        For MVP, simple keyword search. Future: use ChromaDB/FAISS.
        """
        if not self.docs:
            return "No AetherPro documentation loaded."

        # Extract keywords (simple split)
        keywords = set(query.lower().split())

        # Score each doc by keyword frequency
        scored_docs: List[Tuple[int, str, str]] = []

        for name, content in self.docs.items():
            content_lower = content.lower()
            score = sum(1 for kw in keywords if kw in content_lower)

            if score > 0:
                scored_docs.append((score, name, content))

        # Sort by score descending
        scored_docs.sort(reverse=True, key=lambda x: x[0])

        # Build context from top-k docs
        context_parts = []
        for _, name, content in scored_docs[:top_k]:
            # Truncate long docs to first 800 chars
            truncated = content[:800] + "..." if len(content) > 800 else content
            context_parts.append(f"## {name.replace('-', ' ').title()}\n{truncated}")

        return "\n\n".join(context_parts) if context_parts else "No relevant docs found."
