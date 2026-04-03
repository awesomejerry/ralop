"""
Dialogue Facilitator Agent

Moderates conversations to keep them constructive and productive.
"""

from typing import List, Optional
from core.llm_wrapper import LLMWrapper


class DialogueFacilitatorAgent:
    """An LLM agent that facilitates constructive dialogue."""

    def __init__(self, llm_wrapper: LLMWrapper):
        self.llm = llm_wrapper

    async def analyze_tone(self, message: str) -> Dict[str, float]:
        """
        Analyze the emotional tone of a message.

        Args:
            message: The message to analyze

        Returns:
            Dictionary with tone scores (hostile, neutral, constructive)
        """
        prompt = f"""
Analyze the tone of this message:
"{message}"

Return a JSON object with scores (0.0-1.0) for:
- hostile: contains attacks, insults, or hostility
- neutral: factual or non-emotional
- constructive: builds understanding or seeks common ground

Example output: {{"hostile": 0.8, "neutral": 0.1, "constructive": 0.1}}
"""
        return await self.llm.generate(prompt)

    async def suggest_redirection(
        self,
        conversation_history: List[str],
        last_message: str
    ) -> str:
        """
        Suggest how to redirect a conversation that's going off track.

        Args:
            conversation_history: Previous messages in the conversation
            last_message: The message that needs redirecting

        Returns:
            A suggested redirection message
        """
        context = "\n".join(conversation_history)

        prompt = f"""
The conversation is becoming less constructive.

Conversation history:
{context}

Last message:
"{last_message}"

Suggest a message that:
- Acknowledges what was said
- Gently redirects to more productive ground
- Avoids blame or accusation
- Maintains respect for all parties

Return just the suggested message.
"""
        return await self.llm.generate(prompt)
