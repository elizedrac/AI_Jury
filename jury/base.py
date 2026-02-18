"""
Base class for jury members.

Defines the abstract interface for AI-powered jury members.
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from config import get_api_key


class JuryMember(ABC):
    """
    Abstract base class for AI jury members.
    
    Each jury member has a name, personality, initial prompt (case details),
    and access to their respective AI model API.
    """
    
    def __init__(self, name: str, api_key_env: str, initial_prompt: str, personality: str) -> None:
        """
        Initialize a jury member.
        
        Args:
            name: The juror's name
            api_key_env: Environment variable name for the API key
            initial_prompt: The initial case details and instructions
            personality: Description of this juror's personality/deliberation style
        """
        self.name = name
        self.api_key_env = api_key_env
        self.initialPrompt = initial_prompt
        self.personality = personality

    def api_key(self) -> str:
        """Get the API key from environment variables."""
        return get_api_key(self.api_key_env)

    @abstractmethod
    def call_api(self, prompt: str) -> str:
        """
        Call the AI model API to generate a response.
        
        Must be implemented by subclasses for specific AI models.
        
        Args:
            prompt: The prompt to send to the AI model
            
        Returns:
            str: The AI model's response
        """
        raise NotImplementedError

    def vote(self, prompt: str) -> str:
        """Cast a vote (alias for call_api)."""
        return self.call_api(prompt)

    def get_initial_prompt(self) -> str:
        """Get the initial case details prompt."""
        return self.initialPrompt

    def get_name(self) -> str:
        """Get the juror's name."""
        return self.name

    def get_personality(self) -> str:
        """Get the juror's personality description."""
        return self.personality