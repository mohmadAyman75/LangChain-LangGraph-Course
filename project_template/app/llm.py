"""get_llm(role): the ONLY place that knows which model each agent uses.

To change a model, edit MODELS. No agent code changes.
"""

from langchain.chat_models import init_chat_model

MODELS = {
    "fast": {"model": "groq:openai/gpt-oss-20b", "temperature": 0},
    "writer": {"model": "groq:openai/gpt-oss-120b", "temperature": 0.4},
}


def get_llm(role: str):
    cfg = MODELS[role]
    return init_chat_model(cfg["model"], temperature=cfg["temperature"], reasoning_effort="low", max_retries=6)
