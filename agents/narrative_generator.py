"""
Narrative Generator Agent

Creates empathy-building stories to humanize different perspectives.
"""

from typing import Optional
from core.llm_wrapper import LLMWrapper


class NarrativeGeneratorAgent:
    """An LLM agent that generates empathy-building stories."""

    def __init__(self, llm_wrapper: LLMWrapper):
        self.llm = llm_wrapper

    async def generate_humanizing_story(
        self,
        perspective: str,
        scenario: str,
        length: str = "short"
    ) -> str:
        """
        Generate a story that humanizes a specific perspective.

        Args:
            perspective: The group or perspective to humanize
            scenario: A specific scenario or situation
            length: Desired story length (short, medium, long)

        Returns:
            A humanizing story
        """
        prompt = f"""
Write a {length} story that humanizes someone from a {perspective} perspective.

Scenario: {scenario}

The story should:
- Show their humanity, values, and concerns
- Avoid stereotypes or caricatures
- Help the reader empathize with their experience
- Be nuanced and thoughtful

Focus on making the reader feel like they understand this person as a fellow human.
"""
        return await self.llm.generate(prompt)
