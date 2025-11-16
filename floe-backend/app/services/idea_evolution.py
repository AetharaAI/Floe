import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional
import uuid

class IdeaEvolution:
    """
    Track how ideas evolve, merge, and branch over time.

    Creates an "idea genealogy" showing:
    - Parent ideas
    - Child ideas (refinements)
    - Merged ideas
    - Implementation status
    - User ratings
    """

    def __init__(self, evolution_dir: str = "data/idea_evolution"):
        self.evolution_dir = Path(evolution_dir)
        self.evolution_dir.mkdir(parents=True, exist_ok=True)

    def create_idea_node(
        self,
        idea_text: str,
        session_id: str,
        parent_ids: List[str] = None,
        metadata: Dict = None
    ) -> str:
        """
        Create a new idea node in the evolution graph.

        Args:
            idea_text: The idea content
            session_id: Brainstorm session this came from
            parent_ids: IDs of parent ideas (if refined/merged)
            metadata: Additional data (creativity_mode, research, etc.)

        Returns:
            idea_id: Unique ID for this idea
        """
        idea_id = str(uuid.uuid4())

        idea_node = {
            "idea_id": idea_id,
            "text": idea_text,
            "session_id": session_id,
            "parent_ids": parent_ids or [],
            "child_ids": [],
            "created_at": datetime.utcnow().isoformat(),
            "status": "generated",  # generated, refined, merged, implemented, archived
            "user_rating": None,  # 1-5 stars
            "implemented": False,
            "implementation_date": None,
            "metadata": metadata or {},
            "tags": [],
            "notes": ""
        }

        # Save idea node
        idea_file = self.evolution_dir / f"{idea_id}.json"
        idea_file.write_text(json.dumps(idea_node, indent=2))

        # Update parent nodes to include this as child
        if parent_ids:
            for parent_id in parent_ids:
                self._add_child_to_parent(parent_id, idea_id)

        return idea_id

    def _add_child_to_parent(self, parent_id: str, child_id: str):
        """Add child ID to parent idea's child list."""
        parent_file = self.evolution_dir / f"{parent_id}.json"

        if not parent_file.exists():
            return

        parent = json.loads(parent_file.read_text())
        if child_id not in parent["child_ids"]:
            parent["child_ids"].append(child_id)
            parent_file.write_text(json.dumps(parent, indent=2))

    def get_idea(self, idea_id: str) -> Optional[Dict]:
        """Load an idea node by ID."""
        idea_file = self.evolution_dir / f"{idea_id}.json"

        if not idea_file.exists():
            return None

        return json.loads(idea_file.read_text())

    def update_idea_status(
        self,
        idea_id: str,
        status: str = None,
        rating: int = None,
        implemented: bool = None,
        notes: str = None
    ):
        """Update idea node properties."""
        idea = self.get_idea(idea_id)

        if not idea:
            return

        if status:
            idea["status"] = status
        if rating:
            idea["user_rating"] = rating
        if implemented is not None:
            idea["implemented"] = implemented
            if implemented:
                idea["implementation_date"] = datetime.utcnow().isoformat()
        if notes:
            idea["notes"] = notes

        idea_file = self.evolution_dir / f"{idea_id}.json"
        idea_file.write_text(json.dumps(idea, indent=2))

    def get_idea_lineage(self, idea_id: str) -> Dict:
        """
        Get complete lineage (ancestors and descendants) of an idea.

        Returns:
        - ancestors: All parent ideas up the tree
        - descendants: All child ideas down the tree
        - siblings: Other ideas from same parent
        """
        idea = self.get_idea(idea_id)

        if not idea:
            return {"error": "Idea not found"}

        # Get ancestors
        ancestors = []
        current_parents = idea["parent_ids"]

        while current_parents:
            next_parents = []
            for parent_id in current_parents:
                parent = self.get_idea(parent_id)
                if parent:
                    ancestors.append(parent)
                    next_parents.extend(parent["parent_ids"])
            current_parents = next_parents

        # Get descendants
        descendants = []
        current_children = idea["child_ids"]

        while current_children:
            next_children = []
            for child_id in current_children:
                child = self.get_idea(child_id)
                if child:
                    descendants.append(child)
                    next_children.extend(child["child_ids"])
            current_children = next_children

        # Get siblings
        siblings = []
        if idea["parent_ids"]:
            for parent_id in idea["parent_ids"]:
                parent = self.get_idea(parent_id)
                if parent:
                    for sibling_id in parent["child_ids"]:
                        if sibling_id != idea_id:
                            sibling = self.get_idea(sibling_id)
                            if sibling and sibling not in siblings:
                                siblings.append(sibling)

        return {
            "idea": idea,
            "ancestors": ancestors,
            "descendants": descendants,
            "siblings": siblings,
            "depth": len(ancestors),
            "breadth": len(descendants) + len(siblings)
        }

    def get_evolution_graph(self, session_id: Optional[str] = None) -> Dict:
        """
        Get graph visualization data for idea evolution.

        Returns nodes and edges for visualization libraries.

        Format:
        {
            "nodes": [{"id": "...", "label": "...", "type": "..."}],
            "edges": [{"from": "...", "to": "...", "type": "..."}]
        }
        """
        nodes = []
        edges = []

        # Load all ideas
        for idea_file in self.evolution_dir.glob("*.json"):
            idea = json.loads(idea_file.read_text())

            # Filter by session if specified
            if session_id and idea["session_id"] != session_id:
                continue

            # Add node
            nodes.append({
                "id": idea["idea_id"],
                "label": idea["text"][:50] + "..." if len(idea["text"]) > 50 else idea["text"],
                "full_text": idea["text"],
                "status": idea["status"],
                "rating": idea["user_rating"],
                "implemented": idea["implemented"]
            })

            # Add edges from parents
            for parent_id in idea["parent_ids"]:
                edges.append({
                    "from": parent_id,
                    "to": idea["idea_id"],
                    "type": "refined"
                })

        return {
            "nodes": nodes,
            "edges": edges,
            "total_ideas": len(nodes),
            "total_connections": len(edges)
        }

    def get_top_rated_ideas(self, limit: int = 10) -> List[Dict]:
        """Get highest rated ideas across all sessions."""
        all_ideas = []

        for idea_file in self.evolution_dir.glob("*.json"):
            idea = json.loads(idea_file.read_text())
            if idea["user_rating"]:
                all_ideas.append(idea)

        # Sort by rating
        all_ideas.sort(key=lambda x: x["user_rating"], reverse=True)

        return all_ideas[:limit]

    def get_implemented_ideas(self) -> List[Dict]:
        """Get all ideas marked as implemented."""
        implemented = []

        for idea_file in self.evolution_dir.glob("*.json"):
            idea = json.loads(idea_file.read_text())
            if idea["implemented"]:
                implemented.append(idea)

        # Sort by implementation date
        implemented.sort(key=lambda x: x["implementation_date"] or "", reverse=True)

        return implemented

    def get_idea_statistics(self) -> Dict:
        """
        Get statistics about idea generation and evolution.

        Returns:
        - total_ideas: Total ideas generated
        - implemented_count: How many were implemented
        - avg_rating: Average rating
        - most_refined: Ideas with most children
        - deepest_evolution: Longest lineage chain
        """
        all_ideas = []

        for idea_file in self.evolution_dir.glob("*.json"):
            idea = json.loads(idea_file.read_text())
            all_ideas.append(idea)

        if not all_ideas:
            return {"total_ideas": 0}

        # Calculate stats
        implemented = [i for i in all_ideas if i["implemented"]]
        rated = [i for i in all_ideas if i["user_rating"]]
        avg_rating = sum(i["user_rating"] for i in rated) / len(rated) if rated else 0

        # Find most refined (most children)
        most_refined = max(all_ideas, key=lambda x: len(x["child_ids"]))

        # Find deepest evolution
        max_depth = 0
        deepest_idea = None

        for idea in all_ideas:
            lineage = self.get_idea_lineage(idea["idea_id"])
            if lineage["depth"] > max_depth:
                max_depth = lineage["depth"]
                deepest_idea = idea

        return {
            "total_ideas": len(all_ideas),
            "implemented_count": len(implemented),
            "implementation_rate": len(implemented) / len(all_ideas) if all_ideas else 0,
            "avg_rating": round(avg_rating, 2),
            "most_refined_idea": {
                "text": most_refined["text"][:100],
                "children_count": len(most_refined["child_ids"])
            },
            "deepest_evolution": {
                "text": deepest_idea["text"][:100] if deepest_idea else "",
                "depth": max_depth
            }
        }
