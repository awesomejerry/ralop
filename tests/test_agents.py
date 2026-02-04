"""
Tests for agent modules.
"""

import pytest


def test_perspective_taker_agent():
    """Test PerspectiveTakerAgent initialization."""
    from agents.perspective_taker import PerspectiveTakerAgent
    from core.llm_wrapper import LLMWrapper

    llm = LLMWrapper(provider="openai")
    agent = PerspectiveTakerAgent(llm)
    assert agent is not None


def test_dialogue_facilitator_agent():
    """Test DialogueFacilitatorAgent initialization."""
    from agents.dialogue_facilitator import DialogueFacilitatorAgent
    from core.llm_wrapper import LLMWrapper

    llm = LLMWrapper(provider="openai")
    agent = DialogueFacilitatorAgent(llm)
    assert agent is not None


def test_value_mapper_agent():
    """Test ValueMapperAgent initialization."""
    from agents.value_mapper import ValueMapperAgent
    from core.llm_wrapper import LLMWrapper

    llm = LLMWrapper(provider="openai")
    agent = ValueMapperAgent(llm)
    assert agent is not None


def test_narrative_generator_agent():
    """Test NarrativeGeneratorAgent initialization."""
    from agents.narrative_generator import NarrativeGeneratorAgent
    from core.llm_wrapper import LLMWrapper

    llm = LLMWrapper(provider="openai")
    agent = NarrativeGeneratorAgent(llm)
    assert agent is not None
