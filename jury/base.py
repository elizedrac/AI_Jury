from __future__ import annotations
from abc import ABC, abstractmethod
from config import get_api_key

class JuryMember(ABC):    
    def __init__(self, name: str, api_key_env: str, initial_prompt: str) -> None:
        self.name = name
        self.api_key_env = api_key_env
        self.initialPrompt = initial_prompt
        self.memory = [self.initialPrompt]

    def api_key(self) -> str:
        return get_api_key(self.api_key_env)

    @abstractmethod
    def call_api(self, prompt: str) -> str:
        raise NotImplementedError

    def vote(self, prompt: str) -> str:
        return self.call_api(prompt)

    def get_memory(self) -> list[str]:
        return self.memory

    def get_initial_prompt(self) -> str:
        return self.initialPrompt

    def update_memory(self, prompt: str) -> None:
        self.memory.append(prompt)

    def clear_memory(self) -> None:
        self.memory = []

    def get_memory_as_string(self) -> str:
        return "\n".join(self.memory)

    def get_name(self) -> str:
        return self.name