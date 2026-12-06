"""Supervisor: checks the inputs and decides which node runs next."""

from langgraph.graph import END

from app.config import MIN_JOB_KEYWORDS
from app.state import GraphState

JOB_KEYWORDS = ["responsibilities", "requirements", "qualifications", "experience",
                "skills", "role", "apply", "job", "position", "team"]


def check_inputs(state: GraphState) -> str | None:
    """Return a message for the user, or None if the inputs look fine."""
    if len(state["cv_text"].strip()) < 200:
        return "The CV is too short."
    hits = sum(1 for word in JOB_KEYWORDS if word in state["job_text"].lower())
    if hits < MIN_JOB_KEYWORDS:
        return "This text does not look like a job post."
    return None


def detect_phase(state: GraphState) -> str:
    if state.get("profile") is None or state.get("job") is None:
        return "start"
    if state.get("gap") is None:
        return "analyzed"
    return "done"


def run(state: GraphState) -> dict:
    phase = detect_phase(state)
    update = {"events": [f"supervisor: phase = {phase}"]}
    if phase == "start":
        update["input_problem"] = check_inputs(state)
    elif not state["job"].is_valid_job_post:
        update["input_problem"] = "The model says this is not a job post."
    return update


def route(state: GraphState) -> str | list[str]:
    if state.get("input_problem"):
        return END
    phase = detect_phase(state)
    if phase == "start":
        return ["profile_agent", "job_agent"]  # a list -> both run in parallel
    if phase == "analyzed":
        return "scorer"
    return END
