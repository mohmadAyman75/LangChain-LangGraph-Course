"""The shared state of the graph. Every node reads it and returns a partial update."""

import operator
from typing import Annotated, TypedDict

from app.schemas import JobOut, SkillsOut


class GraphState(TypedDict, total=False):
    cv_text: str
    job_text: str
    input_problem: str | None
    profile: SkillsOut
    job: JobOut
    gap: dict
    score: float
    events: Annotated[list[str], operator.add]  # timeline: append, never overwrite
