from __future__ import annotations
import requests  # pyright: ignore[reportMissingModuleSource]
from .base import JuryMember

class OpenAIJuryMember(JuryMember):
    def __init__(self) -> None:
        prompt = "You are a jury member."
        super().__init__("openai", "OPENAI_API_KEY", prompt)

    def call_api(self, prompt: str) -> str:
        # check if api key is valid
        if not self.api_key():
            return "API key is not valid"

        payload = {
            "model": "gpt-4o-mini",
            "input": [
                {"role": "system", "content": self.get_initial_prompt()},
                {"role": "user", "content": prompt}
            ], 
            "max_tokens": 1000,
            "temperature": 0.5
        }
        headers = {
            "Authorization": f"Bearer {self.api_key()}",
            "Content-Type": "application/json"
        }
        try:
            response = requests.post(
                "https://api.openai.com/v1/chat/responses",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            data = response.json()
            
            # get the output text from the data
            output_text = []
            for item in data.get("output", []):
                if item.get("type") == "message":
                    for content in item.get("content", []):
                        if content.get("type") == "output_text":
                            output_text.append(content.get("text", ""))
        
            return "\n".join(output_text).strip()
        except requests.exceptions.RequestException as e:
            return f"Error calling OpenAI API: {e}"

class AnthropicJuryMember(JuryMember):
    def __init__(self) -> None:
        prompt = "You are a jury member."
        super().__init__("anthropic", "ANTHROPIC_API_KEY", prompt)

    def call_api(self, prompt: str) -> str:
        raise NotImplementedError("Implement Anthropic API call here.")

class GeminiJuryMember(JuryMember):
    def __init__(self) -> None:
        prompt = "You are a jury member."
        super().__init__("gemini", "GEMINI_API_KEY", prompt)

    def call_api(self, prompt: str) -> str:
        raise NotImplementedError("Implement Gemini API call here.")
