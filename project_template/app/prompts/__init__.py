from pathlib import Path

PROMPTS_DIR = Path(__file__).parent


def load_prompt(name: str) -> str:
    """Read a prompt file from app/prompts/."""
    return (PROMPTS_DIR / name).read_text(encoding="utf-8")
