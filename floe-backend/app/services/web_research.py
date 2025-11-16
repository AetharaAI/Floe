import httpx
from typing import List, Dict, Optional
from app.config import settings

class WebResearch:
    """Web research integration using Tavily API for grounded brainstorming."""

    def __init__(self):
        self.tavily_api_key = settings.tavily_api_key
        self.base_url = "https://api.tavily.com"

    async def search(self, query: str, max_results: int = 5) -> List[Dict]:
        """
        Search the web for relevant information.

        Args:
            query: Search query
            max_results: Number of results to return

        Returns:
            List of search results with titles, URLs, and snippets
        """
        if not self.tavily_api_key:
            return []

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/search",
                    json={
                        "api_key": self.tavily_api_key,
                        "query": query,
                        "max_results": max_results,
                        "search_depth": "basic",
                        "include_answer": True,
                        "include_raw_content": False
                    },
                    timeout=10.0
                )

                if response.status_code == 200:
                    data = response.json()
                    return data.get("results", [])
                else:
                    print(f"Tavily API error: {response.status_code}")
                    return []

        except Exception as e:
            print(f"Web research failed: {str(e)}")
            return []

    async def validate_idea(self, idea: str) -> Dict:
        """
        Validate an idea by researching existing solutions and market.

        Returns validation report with:
        - existing_solutions: Similar products/ideas found
        - market_trends: Current trends in the space
        - opportunities: Gaps identified
        - risk_level: Low/Medium/High based on saturation
        """
        # Search for similar solutions
        similar = await self.search(f"{idea} existing solutions products", max_results=3)

        # Search for market trends
        trends = await self.search(f"{idea} market trends 2024 2025", max_results=3)

        # Search for gaps/opportunities
        gaps = await self.search(f"{idea} problems challenges unsolved", max_results=3)

        # Determine risk level based on results
        risk_level = "Low"
        if len(similar) > 5:
            risk_level = "High"  # Very saturated market
        elif len(similar) > 2:
            risk_level = "Medium"

        return {
            "idea": idea,
            "existing_solutions": similar,
            "market_trends": trends,
            "opportunities": gaps,
            "risk_level": risk_level,
            "saturation_score": len(similar)
        }

    async def enrich_context(self, prompt: str) -> str:
        """
        Enrich brainstorm prompt with real-time web context.

        Searches for:
        - Latest trends related to prompt
        - Recent innovations
        - Industry news

        Returns enriched context string for RAG.
        """
        results = await self.search(f"{prompt} latest trends innovations 2024", max_results=5)

        if not results:
            return ""

        context_parts = ["## Real-Time Web Context\n"]

        for i, result in enumerate(results, 1):
            context_parts.append(f"**{i}. {result.get('title', 'No title')}**")
            context_parts.append(f"{result.get('content', result.get('snippet', 'No content'))}\n")

        return "\n".join(context_parts)

    async def find_analogies(self, concept: str) -> List[str]:
        """
        Find analogies from other domains for lateral thinking.

        Searches for how similar problems are solved in:
        - Nature (biomimicry)
        - Other industries
        - Historical innovations
        """
        searches = [
            f"how nature solves {concept}",
            f"{concept} solutions in other industries",
            f"creative approaches to {concept}"
        ]

        analogies = []

        for search_query in searches:
            results = await self.search(search_query, max_results=2)
            for result in results:
                analogies.append({
                    "source": result.get("title", "Unknown"),
                    "insight": result.get("content", result.get("snippet", ""))[:200]
                })

        return analogies
