from typing import Dict, List
import random

class CreativityModes:
    """
    Different creative thinking techniques to enhance brainstorming.

    Inspired by flow state psychology and proven ideation frameworks.
    """

    MODES = {
        "balanced": {
            "name": "Balanced Flow",
            "description": "Default mode - creative yet practical",
            "temperature": 0.8,
            "system_modifier": ""
        },
        "divergent": {
            "name": "Divergent Thinking",
            "description": "Maximum creativity - quantity over quality",
            "temperature": 0.95,
            "system_modifier": """
DIVERGENT MODE ACTIVATED:
- Prioritize QUANTITY over quality
- No self-censoring
- Wild, unconventional ideas encouraged
- Defer judgment completely
- Build on every idea, even "bad" ones
"""
        },
        "scamper": {
            "name": "SCAMPER Framework",
            "description": "Structured creative manipulation",
            "temperature": 0.8,
            "system_modifier": """
SCAMPER TECHNIQUE:
For each idea, consider:
- SUBSTITUTE: What can be replaced?
- COMBINE: What can be merged?
- ADAPT: What can be modified from elsewhere?
- MODIFY: What can be amplified or minimized?
- PUT TO OTHER USE: New applications?
- ELIMINATE: What can be removed?
- REVERSE: What if we did the opposite?
"""
        },
        "first_principles": {
            "name": "First Principles",
            "description": "Break down to fundamental truths",
            "temperature": 0.7,
            "system_modifier": """
FIRST PRINCIPLES THINKING:
1. Break down the problem to absolute fundamentals
2. Question every assumption
3. Rebuild solutions from ground truth
4. Ignore conventional wisdom
5. Focus on "what must be true" not "what usually works"
"""
        },
        "lateral": {
            "name": "Lateral Thinking",
            "description": "Cross-domain analogies and random connections",
            "temperature": 0.9,
            "system_modifier": """
LATERAL THINKING MODE:
- Jump between unrelated domains
- Force unexpected connections
- Use random word associations
- Apply solutions from nature, history, other industries
- "What would [X] do?" where X is random
"""
        },
        "constraint": {
            "name": "Constraint Boxing",
            "description": "Creative limits boost innovation",
            "temperature": 0.8,
            "system_modifier": """
CONSTRAINT BOXING:
Generate ideas with artificial constraints:
- Must be built in 1 week
- Budget: $100 maximum
- No code allowed
- Must use existing tools only
- Constraints spark creativity!
"""
        },
        "reverse": {
            "name": "Reverse Thinking",
            "description": "What if we did the opposite?",
            "temperature": 0.85,
            "system_modifier": """
REVERSE THINKING:
1. Define normal/expected approach
2. Reverse every assumption
3. Do the OPPOSITE
4. Find value in the inversion
5. Sometimes backwards is forwards
"""
        },
        "rapid_fire": {
            "name": "Rapid Fire",
            "description": "Speed over depth - fast idea generation",
            "temperature": 0.9,
            "system_modifier": """
RAPID FIRE MODE:
- Generate ideas FAST
- One sentence per idea
- No elaboration yet
- Speed builds momentum
- Aim for 20+ ideas in 30 seconds
"""
        },
        "deep_dive": {
            "name": "Deep Dive",
            "description": "Progressive elaboration from seed idea",
            "temperature": 0.75,
            "system_modifier": """
DEEP DIVE MODE:
- Start with one core concept
- Elaborate deeply and systematically
- Explore every branch
- Build complete mental model
- Quality over quantity
"""
        }
    }

    @classmethod
    def get_mode(cls, mode_name: str) -> Dict:
        """Get creativity mode configuration."""
        return cls.MODES.get(mode_name, cls.MODES["balanced"])

    @classmethod
    def list_modes(cls) -> List[Dict]:
        """List all available creativity modes."""
        return [
            {
                "id": key,
                "name": value["name"],
                "description": value["description"]
            }
            for key, value in cls.MODES.items()
        ]

    @classmethod
    def get_inspiration_prompt(cls) -> str:
        """
        Generate random inspiration to spark creativity.

        Returns a random element for forced association.
        """
        inspirations = [
            # Nature
            "How does a river solve this?",
            "What would a bee swarm do?",
            "Think like mycelium networks",
            "How do trees communicate?",

            # Historical
            "What would Da Vinci design?",
            "How would the Wright Brothers approach this?",
            "What would Bell Labs have built?",

            # Business
            "What would a 10-year-old build?",
            "How would a chef solve this?",
            "What would a game designer do?",

            # Constraints
            "Design this for Mars colonists",
            "Build it with 1800s technology",
            "Make it work underwater",

            # Random words for forced association
            "Incorporate: Ocean, Quantum, Dance",
            "Combine: Music, Architecture, AI",
            "Blend: Speed, Silence, Chaos",

            # Philosophical
            "What if time didn't exist?",
            "Design for abundance, not scarcity",
            "What breaks all the rules?",

            # Provocations
            "Make it 100x bigger",
            "Make it invisible",
            "What if it was alive?",
            "Remove all software"
        ]

        return random.choice(inspirations)

    @classmethod
    def generate_warm_up(cls) -> Dict:
        """
        Generate a creative warm-up exercise.

        Gets the brain into flow state before main brainstorm.
        """
        exercises = [
            {
                "type": "divergent",
                "prompt": "List 20 uses for a brick in 60 seconds",
                "purpose": "Activates divergent thinking pathways"
            },
            {
                "type": "lateral",
                "prompt": "How is your problem like baking bread?",
                "purpose": "Practices cross-domain thinking"
            },
            {
                "type": "constraint",
                "prompt": "Solve your problem with only paper and tape",
                "purpose": "Embraces creative constraints"
            },
            {
                "type": "reverse",
                "prompt": "How would you make this problem WORSE?",
                "purpose": "Reverse thinking reveals solutions"
            },
            {
                "type": "random",
                "prompt": f"Connect your idea to: {random.choice(['ocean waves', 'jazz music', 'ant colonies', 'lightning'])}",
                "purpose": "Forces unexpected connections"
            }
        ]

        return random.choice(exercises)

    @classmethod
    def build_enhanced_prompt(
        cls,
        base_prompt: str,
        mode_name: str,
        include_inspiration: bool = True
    ) -> str:
        """
        Build enhanced system prompt with creativity mode and inspiration.
        """
        mode = cls.get_mode(mode_name)

        enhanced = base_prompt + "\n\n" + mode["system_modifier"]

        if include_inspiration and mode_name != "first_principles":
            inspiration = cls.get_inspiration_prompt()
            enhanced += f"\n\nINSPIRATION SPARK: {inspiration}\n"

        return enhanced

    @classmethod
    def get_random_mode(cls) -> str:
        """Get a random creativity mode for serendipity."""
        return random.choice(list(cls.MODES.keys()))
