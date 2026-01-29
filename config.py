import os
from pathlib import Path

_ENV_LOADED = False

def load_env() -> None:
    global _ENV_LOADED
    if _ENV_LOADED:
        return

    env_file = Path(__file__).resolve().parent / ".env"
    if not env_file.exists():
        _ENV_LOADED = True
        return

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
    load_env()
    return os.environ.get(env_var_name, "")
