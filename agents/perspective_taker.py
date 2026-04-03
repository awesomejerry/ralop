"""
Perspective-Taking Agent

Helps users understand opposing viewpoints by role-playing and translating perspectives.
"""

from typing import Optional, Dict, Any
from core.llm_wrapper import LLMWrapper


class PerspectiveTakerAgent:
    """An LLM agent that helps users understand opposing perspectives."""

    def __init__(self, llm_wrapper: LLMWrapper):
        self.llm = llm_wrapper

    async def explain_viewpoint(
        self,
        user_statement: str,
        target_perspective: str,
        tone: str = "empathetic"
    ) -> str:
        """
        Explain a viewpoint from a specific perspective.

        Args:
            user_statement: The user's statement to translate
            target_perspective: The perspective to adopt (e.g., "conservative", "progressive")
            tone: The tone to use (empathetic, neutral, analytical)

        Returns:
            An explanation of how the user's statement might be heard from that perspective
        """
        prompt = f"""
You are helping build understanding across different perspectives.

User statement: "{user_statement}"

Explain how this statement might be heard from a {target_perspective} perspective.
Focus on:
- What values or concerns might be triggered
- What fears or hopes the statement might evoke
- How to rephrase it in a way that builds bridges rather than walls

Be {tone} and constructive. Avoid judgment.
"""
        return await self.llm.generate(prompt)

    async def suggest_followup(
        self,
        conversation_context: str,
        last_response: str
    ) -> str:
        """
        Suggest a constructive follow-up question to deepen understanding.

        Args:
            conversation_context: The full conversation history
            last_response: The most recent response from the other party

        Returns:
            A suggested follow-up question or statement
        """
        prompt = f"""
You are facilitating a constructive dialogue across different perspectives.

Conversation context:
{conversation_context}

Last response:
"{last_response}"

Suggest a follow-up that:
- Asks about values or concerns behind their position
- Builds on what was shared rather than attacking it
- Opens up space for mutual understanding

Return just the suggested question/statement.
"""
        return await self.llm.generate(prompt)
