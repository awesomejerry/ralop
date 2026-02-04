"""
Value Mapper Agent

Identifies and visualizes shared values across different perspectives.
"""

from typing import List, Dict
from core.llm_wrapper import LLMWrapper


class ValueMapperAgent:
    """An LLM agent that identifies shared values."""

    def __init__(self, llm_wrapper: LLMWrapper):
        self.llm = llm_wrapper

    async def extract_values(self, text: str) -> List[str]:
        """
        Extract core values from a statement.

        Args:
            text: The text to analyze

        Returns:
            List of values mentioned or implied
        """
        prompt = f"""
Extract the core values expressed in this text:
"{text}"

Return a list of values (e.g., freedom, safety, equality, tradition, etc.).
Format as a Python list: ["value1", "value2", ...]
"""
        return await self.llm.generate(prompt)

    async def find_common_ground(
        self,
        view_a: str,
        view_b: str
    ) -> Dict[str, str]:
        """
        Find shared values between two viewpoints.

        Args:
            view_a: First viewpoint
            view_b: Second viewpoint

        Returns:
            Dictionary mapping shared values to brief explanations
        """
        prompt = f"""
Find common ground between these two viewpoints:

View A: "{view_a}"

View B: "{view_b}"

Identify values they share and explain how each viewpoint expresses that value.
Return as JSON: {{"value": "explanation", ...}}
"""
        return await self.llm.generate(prompt)
