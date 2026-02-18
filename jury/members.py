"""
Jury member implementations using different AI model APIs.

This module defines jury members powered by OpenAI, Anthropic, and Gemini models.
Each member has a name, personality, and calls their respective API for responses.
"""

from __future__ import annotations
import requests  # pyright: ignore[reportMissingModuleSource]
from .base import JuryMember
from google import genai


class OpenAIJuryMember(JuryMember):
    """Jury member powered by OpenAI's GPT-4o-mini model."""
    
    def __init__(self, prompt: str, name: str, personality: str) -> None:
        super().__init__(name, "OPENAI_API_KEY", initial_prompt=prompt, personality=personality)

    def call_api(self, prompt: str) -> str:
        """
        Call OpenAI API to generate jury member's response.
        
        Args:
            prompt: The deliberation prompt including conversation history
            
        Returns:
            str: The model's response or error message
        """
        if not self.api_key():
            return "API key is not valid"

        payload = {
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": "your name is " + self.get_name() + " and your personality can be described as " + self.get_personality() + ". "},
                {"role": "user", "content": prompt},
            ],
            "max_tokens": 1000,
            "temperature": 0.5,
        }
        headers = {
            "Authorization": f"Bearer {self.api_key()}",
            "Content-Type": "application/json"
        }
        try:
            response = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers=headers,
                json=payload,
            )
            response.raise_for_status()
            data = response.json()
            return (
                data.get("choices", [{}])[0]
                .get("message", {})
                .get("content", "")
                .strip()
            )
        except requests.exceptions.RequestException as e:
            return f"Error calling OpenAI API: {e}"


class AnthropicJuryMember(JuryMember):
    """Jury member powered by Anthropic's Claude Sonnet 4 model."""
    
    def __init__(self, prompt: str, name: str, personality: str) -> None:
        super().__init__(name, "ANTHROPIC_API_KEY", initial_prompt=prompt, personality=personality)

    def call_api(self, prompt: str) -> str:
        """
        Call Anthropic API to generate jury member's response.
        
        Args:
            prompt: The deliberation prompt including conversation history
            
        Returns:
            str: The model's response or error message
        """
        if not self.api_key():
            return "API key is not valid"

        payload = {
            "model": "claude-sonnet-4-20250514",
            "max_tokens": 1024,
            "system": "your name is " + self.get_name() + " and your personality can be described as " + self.get_personality() + ". ",
            "messages": [
                {"role": "user", "content": prompt},
            ],
        }
        headers = {
            "x-api-key": self.api_key(),
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        }
        try:
            response = requests.post("https://api.anthropic.com/v1/messages", headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()
            return data.get("content", [{}])[0].get("text", "").strip()
        except requests.exceptions.RequestException as e:
            return f"Error calling Anthropic API: {e}"     


class GeminiJuryMember(JuryMember):
    """Jury member powered by Google's Gemini 2.5 Flash model."""
    
    def __init__(self, prompt: str, name: str, personality: str) -> None:
        super().__init__(name, "GEMINI_API_KEY", initial_prompt=prompt, personality=personality)

    def call_api(self, prompt: str) -> str:
        """
        Call Gemini API to generate jury member's response.
        
        Args:
            prompt: The deliberation prompt including conversation history
            
        Returns:
            str: The model's response or error message
        """
        if not self.api_key():
            return "API key is not valid"

        client = genai.Client(api_key=self.api_key())
        system_text = (
            "your name is "
            + self.get_name()
            + " and your personality can be described as "
            + self.get_personality()
            + ". "
        )
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=system_text + "\n\n" + prompt,
        )
        return response.text or ""