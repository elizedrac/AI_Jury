"""
Configuration module for loading environment variables.

Handles loading API keys from .env file for OpenAI, Anthropic, and Gemini APIs.
"""

import os
from pathlib import Path

_ENV_LOADED = False


def load_env() -> None:
    """
    Load environment variables from .env file.
    
    Reads key=value pairs from .env file and sets them in os.environ.
    Only loads once per session. Skips comments and malformed lines.
    """
    global _ENV_LOADED
    if _ENV_LOADED:
        return

    env_file = Path(__file__).resolve().parent / ".env"
    if not env_file.exists():
        _ENV_LOADED = True
        return

    # Parse .env file line by line
    for raw_line in env_file.read_text().splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("'").strip('"')
        if key and key not in os.environ:
            os.environ[key] = value

    _ENV_LOADED = True


def get_api_key(env_var_name: str) -> str:
    """
    Get API key from environment variables.
    
    Loads .env file if not already loaded, then returns the requested key.
    
    Args:
        env_var_name: Name of the environment variable (e.g., 'OPENAI_API_KEY')
        
    Returns:
        str: The API key value, or empty string if not found
    """
    load_env()
    return os.environ.get(env_var_name, "")
