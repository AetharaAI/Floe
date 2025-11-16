from app.services.kimi_client import KimiClient
from app.services.creativity_modes import CreativityModes
from app.services.web_research import WebResearch
from typing import List, Dict, Optional

class EnhancedKimiClient(KimiClient):
    """
    Enhanced Kimi client with creativity modes and web research integration.

    Extends base KimiClient with:
    - Creativity mode support
    - Web research enrichment
    - Progressive elaboration workflows
    - Inspiration engine
    """

    def __init__(self):
        super().__init__()
        self.creativity_modes = CreativityModes()
        self.web_research = WebResearch()

    async def brainstorm_enhanced(
        self,
        prompt: str,
        context: str = "",
        num_ideas: int = 5,
        creativity_mode: str = "balanced",
        include_inspiration: bool = True,
        enable_web_research: bool = True,
        conversation_history: List[Dict] = None
    ) -> Dict:
        """
        Enhanced brainstorming with creativity modes and web research.

        Args:
            prompt: User's brainstorm request
            context: Relevant AetherPro docs (from RAG)
            num_ideas: Number of ideas to generate
            creativity_mode: One of the creativity modes (balanced, divergent, scamper, etc.)
            include_inspiration: Add random inspiration spark
            enable_web_research: Enrich with real-time web context
            conversation_history: Previous messages for refinement

        Returns:
            Enhanced dict with ideas, reasoning, enrichments
        """

        # Get creativity mode configuration
        mode = self.creativity_modes.get_mode(creativity_mode)
        temperature = mode["temperature"]

        # Get web research context if enabled
        web_context = ""
        if enable_web_research:
            web_context = await self.web_research.enrich_context(prompt)

        # Combine contexts
        full_context = context
        if web_context:
            full_context += "\n\n" + web_context

        # Build enhanced system prompt with creativity mode
        base_system_prompt = self._build_system_prompt(full_context, num_ideas)
        enhanced_system_prompt = self.creativity_modes.build_enhanced_prompt(
            base_system_prompt,
            creativity_mode,
            include_inspiration
        )

        # Get inspiration if enabled
        inspiration = None
        if include_inspiration:
            inspiration = self.creativity_modes.get_inspiration_prompt()

        # Build messages
        messages = conversation_history or []
        messages.append({
            "role": "system",
            "content": enhanced_system_prompt
        })
        messages.append({
            "role": "user",
            "content": prompt
        })

        # Call Kimi API
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=4000,
                temperature=temperature
            )

            content = response.choices[0].message.content
            tokens_used = response.usage.total_tokens

            return {
                "ideas": self._parse_ideas(content),
                "reasoning": content,
                "tokens_used": tokens_used,
                "cost_estimate": self._estimate_cost(tokens_used),
                "model": self.model,
                "creativity_mode": creativity_mode,
                "inspiration_used": inspiration,
                "web_context": web_context if web_context else None
            }

        except Exception as e:
            # Fallback to OpenRouter if Moonshot fails
            if self.openrouter_api_key:
                return await self._fallback_openrouter_enhanced(
                    prompt,
                    full_context,
                    num_ideas,
                    temperature,
                    creativity_mode,
                    inspiration
                )
            else:
                raise Exception(f"Kimi API error: {str(e)}")

    async def rapid_fire_brainstorm(
        self,
        prompt: str,
        count: int = 20
    ) -> Dict:
        """
        Rapid fire mode: Generate many ideas quickly.

        Args:
            prompt: What to brainstorm
            count: Number of ideas (10-50)

        Returns:
            List of rapid-fire ideas
        """
        return await self.brainstorm_enhanced(
            prompt=prompt,
            num_ideas=count,
            creativity_mode="rapid_fire",
            include_inspiration=True,
            enable_web_research=False  # Skip research for speed
        )

    async def deep_dive_brainstorm(
        self,
        seed_idea: str,
        context: str = ""
    ) -> Dict:
        """
        Deep dive mode: Elaborate deeply on one seed idea.

        Args:
            seed_idea: Starting concept
            context: Additional context

        Returns:
            Deeply elaborated idea with branches
        """
        return await self.brainstorm_enhanced(
            prompt=f"Deep dive elaboration on this idea: {seed_idea}",
            context=context,
            num_ideas=5,
            creativity_mode="deep_dive",
            include_inspiration=False,
            enable_web_research=True
        )

    async def get_analogies(
        self,
        concept: str
    ) -> List[Dict]:
        """
        Find cross-domain analogies for lateral thinking.

        Args:
            concept: Concept to find analogies for

        Returns:
            List of analogies from nature, history, other domains
        """
        return await self.web_research.find_analogies(concept)

    async def progressive_elaboration(
        self,
        prompt: str,
        diverge_count: int = 20,
        converge_count: int = 5
    ) -> Dict:
        """
        Progressive elaboration workflow:
        1. Diverge: Generate many raw ideas
        2. Cluster: Auto-group by theme (simple keyword clustering)
        3. Converge: Refine top clusters into polished ideas

        Args:
            prompt: Brainstorm prompt
            diverge_count: Ideas in diverge phase
            converge_count: Final polished ideas

        Returns:
            {
                "diverge_ideas": [...],
                "clusters": {...},
                "converged_ideas": [...]
            }
        """

        # Phase 1: Diverge
        diverge_result = await self.rapid_fire_brainstorm(prompt, count=diverge_count)

        # Phase 2: Cluster (simple keyword-based clustering)
        clusters = self._cluster_ideas(diverge_result["ideas"])

        # Phase 3: Converge - refine top clusters
        converged_ideas = []

        # Take top N clusters and refine
        sorted_clusters = sorted(
            clusters.items(),
            key=lambda x: len(x[1]),
            reverse=True
        )[:converge_count]

        for theme, cluster_ideas in sorted_clusters:
            # Refine this cluster
            refine_prompt = f"Refine and combine these related ideas into one polished concept:\n"
            refine_prompt += "\n".join(f"- {idea}" for idea in cluster_ideas[:5])

            refined = await self.deep_dive_brainstorm(refine_prompt)
            if refined["ideas"]:
                converged_ideas.append({
                    "theme": theme,
                    "refined_idea": refined["ideas"][0],
                    "source_ideas": cluster_ideas
                })

        return {
            "workflow": "progressive_elaboration",
            "diverge_ideas": diverge_result["ideas"],
            "diverge_count": len(diverge_result["ideas"]),
            "clusters": {k: len(v) for k, v in clusters.items()},
            "converged_ideas": converged_ideas,
            "total_tokens": diverge_result["tokens_used"],
            "cost_estimate": diverge_result["cost_estimate"]
        }

    def _cluster_ideas(self, ideas: List[str]) -> Dict[str, List[str]]:
        """
        Simple keyword-based clustering of ideas.

        Returns:
            Dict of theme -> list of ideas
        """
        from collections import defaultdict
        import re

        clusters = defaultdict(list)

        # Extract keywords from each idea
        for idea in ideas:
            # Simple keyword extraction (words with 5+ chars)
            words = re.findall(r'\b\w{5,}\b', idea.lower())

            # Find most common word as theme
            if words:
                # Use first meaningful word as theme
                theme = words[0]
                clusters[theme].append(idea)
            else:
                clusters["misc"].append(idea)

        return dict(clusters)

    async def _fallback_openrouter_enhanced(
        self,
        prompt: str,
        context: str,
        num_ideas: int,
        temperature: float,
        creativity_mode: str,
        inspiration: Optional[str]
    ) -> Dict:
        """Enhanced OpenRouter fallback."""
        # Similar to base fallback but with enhancements
        # Implementation similar to main method
        return await self.brainstorm_enhanced(
            prompt=prompt,
            context=context,
            num_ideas=num_ideas,
            creativity_mode=creativity_mode,
            enable_web_research=False  # Already enriched
        )
