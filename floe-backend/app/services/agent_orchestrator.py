import httpx
from typing import Dict, List, Optional
from app.config import settings

class AgentOrchestrator:
    """
    Orchestrate collaboration between Floe and other AetherPro agents.

    Integrations:
    - Aletheia Flux: Research and fact-checking
    - Mini-Flux: Visual mockups for ideas
    - Persi: Task breakdown and planning
    - Future: AetherBus messaging for async coordination
    """

    def __init__(self):
        self.aletheia_url = settings.aletheia_flux_url
        self.miniflux_url = settings.miniflux_url
        self.persi_url = settings.persi_url

    async def research_idea_with_aletheia(self, idea: str) -> Dict:
        """
        Send idea to Aletheia Flux for research and validation.

        Returns:
        - sources: Credible sources found
        - facts: Verified facts
        - concerns: Potential issues
        - validation: Overall assessment
        """
        if not self.aletheia_url:
            return {
                "available": False,
                "message": "Aletheia Flux not configured"
            }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.aletheia_url}/api/research",
                    json={
                        "query": f"Research and validate this idea: {idea}",
                        "depth": "quick"  # or "deep" for thorough research
                    },
                    timeout=30.0
                )

                if response.status_code == 200:
                    data = response.json()
                    return {
                        "available": True,
                        "sources": data.get("sources", []),
                        "summary": data.get("summary", ""),
                        "validation": data.get("validation", "Unable to validate"),
                        "confidence": data.get("confidence", 0.0)
                    }
                else:
                    return {
                        "available": False,
                        "message": f"Aletheia error: {response.status_code}"
                    }

        except Exception as e:
            return {
                "available": False,
                "message": f"Aletheia connection failed: {str(e)}"
            }

    async def generate_visual_with_miniflux(
        self,
        idea: str,
        style: str = "concept art"
    ) -> Dict:
        """
        Send idea to Mini-Flux for visual mockup generation.

        Returns:
        - image_url: Generated image URL
        - prompt_used: Image generation prompt
        """
        if not self.miniflux_url:
            return {
                "available": False,
                "message": "Mini-Flux not configured"
            }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.miniflux_url}/api/generate",
                    json={
                        "prompt": f"{style} of: {idea}",
                        "aspect_ratio": "16:9",
                        "quality": "standard"
                    },
                    timeout=60.0  # Image gen takes longer
                )

                if response.status_code == 200:
                    data = response.json()
                    return {
                        "available": True,
                        "image_url": data.get("image_url", ""),
                        "prompt_used": data.get("prompt", "")
                    }
                else:
                    return {
                        "available": False,
                        "message": f"Mini-Flux error: {response.status_code}"
                    }

        except Exception as e:
            return {
                "available": False,
                "message": f"Mini-Flux connection failed: {str(e)}"
            }

    async def breakdown_with_persi(self, idea: str) -> Dict:
        """
        Send idea to Persi for task breakdown and planning.

        Returns:
        - tasks: List of actionable tasks
        - timeline: Estimated timeline
        - dependencies: Task dependencies
        """
        if not self.persi_url:
            return {
                "available": False,
                "message": "Persi not configured"
            }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.persi_url}/api/breakdown",
                    json={
                        "goal": idea,
                        "detail_level": "medium"
                    },
                    timeout=30.0
                )

                if response.status_code == 200:
                    data = response.json()
                    return {
                        "available": True,
                        "tasks": data.get("tasks", []),
                        "timeline": data.get("timeline", ""),
                        "next_action": data.get("next_action", "")
                    }
                else:
                    return {
                        "available": False,
                        "message": f"Persi error: {response.status_code}"
                    }

        except Exception as e:
            return {
                "available": False,
                "message": f"Persi connection failed: {str(e)}"
            }

    async def enrich_idea_with_agents(
        self,
        idea: str,
        enable_research: bool = True,
        enable_visual: bool = False,
        enable_planning: bool = False
    ) -> Dict:
        """
        Enrich a single idea by calling multiple agents in parallel.

        Returns enhanced idea with:
        - original: Original idea text
        - research: Aletheia research results
        - visual: Mini-Flux mockup
        - plan: Persi task breakdown
        """
        enriched = {
            "original": idea,
            "research": None,
            "visual": None,
            "plan": None
        }

        # Call agents in parallel (async)
        tasks = []

        if enable_research:
            enriched["research"] = await self.research_idea_with_aletheia(idea)

        if enable_visual:
            enriched["visual"] = await self.generate_visual_with_miniflux(idea)

        if enable_planning:
            enriched["plan"] = await self.breakdown_with_persi(idea)

        return enriched

    async def collaborative_brainstorm(
        self,
        prompt: str,
        num_ideas: int = 5
    ) -> Dict:
        """
        Full collaborative brainstorm workflow:

        1. Floe generates initial ideas
        2. Aletheia validates top ideas
        3. Mini-Flux creates visuals for best ones
        4. Persi breaks down implementation

        Returns complete brainstorm package.
        """
        # This will be called from the main brainstorm endpoint
        # For now, just structure the response
        return {
            "workflow": "collaborative",
            "stages": [
                "idea_generation",
                "research_validation",
                "visual_mockup",
                "task_planning"
            ],
            "agents_used": ["Floe", "Aletheia", "Mini-Flux", "Persi"]
        }

    def get_agent_status(self) -> Dict:
        """
        Check which AetherPro agents are available.

        Returns:
        - aletheia: bool
        - miniflux: bool
        - persi: bool
        """
        return {
            "aletheia_flux": bool(self.aletheia_url),
            "mini_flux": bool(self.miniflux_url),
            "persi": bool(self.persi_url),
            "message": "Configure agent URLs in .env for full collaboration"
        }
