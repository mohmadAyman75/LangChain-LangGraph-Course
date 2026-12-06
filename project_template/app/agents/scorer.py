"""Scorer node: gap report + match score in plain Python (no LLM)."""

from app.state import GraphState
from app.tools.skills import compute_gap, match_score


def run(state: GraphState) -> dict:
    gap = compute_gap(state["profile"].skills, state["job"].must_have)
    score = match_score(gap)
    return {"gap": gap, "score": score, "events": [f"scorer: score = {score}"]}
