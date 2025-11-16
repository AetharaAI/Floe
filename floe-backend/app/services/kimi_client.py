import os
from openai import OpenAI
from typing import List, Dict, Optional
from app.config import settings

class KimiClient:
    """Wrapper for Kimi K2-Thinking API via Moonshot."""

    def __init__(self):
        self.client = OpenAI(
            api_key=settings.moonshot_api_key,
            base_url="https://api.moonshot.cn/v1"
        )
        self.model = "moonshot-v1-128k"

    def brainstorm(
        self,
        prompt: str,
        context: str = "",
        num_ideas: int = 5,
        temperature: float = 0.8,
        conversation_history: List[Dict] = None
    ) -> Dict:
        """
        Generate ideas with step-by-step reasoning.

        Args:
            prompt: User's brainstorm request
            context: Relevant AetherPro docs (from RAG)
            num_ideas: Number of ideas to generate
            temperature: Creativity level (0.7-0.9 recommended)
            conversation_history: Previous messages for refinement

        Returns:
            Dict with ideas, reasoning, tokens, cost
        """

        system_prompt = self._build_system_prompt(context, num_ideas)

        messages = conversation_history or []
        messages.append({
            "role": "system",
            "content": system_prompt
        })
        messages.append({
            "role": "user",
            "content": prompt
        })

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
                "model": self.model
            }

        except Exception as e:
            # Fallback to OpenRouter if Moonshot fails
            if settings.openrouter_api_key:
                return self._fallback_openrouter(prompt, context, num_ideas)
            else:
                raise Exception(f"Kimi API error: {str(e)}")

    def _build_system_prompt(self, context: str, num_ideas: int) -> str:
        """Construct system prompt with context."""
        return f"""You are Floe, an AI brainstorming agent for AetherPro Technologies.

Your specialty: Generating creative, actionable ideas for AI infrastructure and agent systems.

CONTEXT - AetherPro Ecosystem:
{context if context else "No specific context provided."}

YOUR TASK:
1. Generate {num_ideas} distinct, actionable ideas
2. Show step-by-step reasoning for each idea
3. Validate ideas against AetherPro's architecture and philosophy
4. Assess technical feasibility and business impact
5. Keep ideas grounded but ambitious

OUTPUT FORMAT:
For each idea, use this structure:

**Idea N: [Catchy Title]**

**Concept:** [1-2 sentence description]

**Reasoning:**
- Step 1: [Why this problem matters]
- Step 2: [How this solution works]
- Step 3: [Integration with existing systems]

**Feasibility:** [Technical assessment - Easy/Medium/Hard]

**Impact:** [Potential value - Low/Medium/High]

**Next Steps:** [First action to prototype]

---

IMPORTANT:
- Reference actual AetherPro projects (AetherOS, AetherBus, Mini-Flux, etc.)
- Avoid generic startup advice - be specific to AI agents and infrastructure
- Balance innovation with practicality
- If unsure about technical details, acknowledge gaps honestly"""

    def _parse_ideas(self, text: str) -> List[str]:
        """Extract individual ideas from response."""
        import re

        # Split by **Idea N:** headers
        ideas = re.split(r'\*\*Idea \d+:', text)

        # Remove empty first element and clean up
        parsed_ideas = []
        for idea in ideas[1:]:  # Skip first split (before first idea)
            # Extract everything until next idea or end
            idea_text = idea.split('---')[0].strip()
            if idea_text:
                parsed_ideas.append(f"**Idea {len(parsed_ideas) + 1}:** {idea_text}")

        return parsed_ideas

    def _estimate_cost(self, tokens: int) -> float:
        """Calculate cost based on Moonshot pricing (~$0.012/1K tokens)."""
        return round((tokens / 1000) * 0.012, 4)

    def _fallback_openrouter(
        self,
        prompt: str,
        context: str,
        num_ideas: int
    ) -> Dict:
        """Use OpenRouter as backup if Moonshot fails."""
        try:
            fallback_client = OpenAI(
                api_key=settings.openrouter_api_key,
                base_url="https://openrouter.ai/api/v1"
            )

            system_prompt = self._build_system_prompt(context, num_ideas)

            response = fallback_client.chat.completions.create(
                model="moonshot/kimi-k2-thinking",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=4000,
                temperature=0.8
            )

            content = response.choices[0].message.content
            tokens = response.usage.total_tokens

            return {
                "ideas": self._parse_ideas(content),
                "reasoning": content,
                "tokens_used": tokens,
                "cost_estimate": self._estimate_cost(tokens),
                "model": "openrouter/kimi-k2"
            }

        except Exception as e:
            raise Exception(f"Both Moonshot and OpenRouter failed: {str(e)}")
