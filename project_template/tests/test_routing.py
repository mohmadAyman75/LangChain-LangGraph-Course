from types import SimpleNamespace

from langgraph.graph import END

from app.agents.supervisor import route


def test_start_runs_both_agents_in_parallel():
    assert route({"cv_text": "x", "job_text": "y"}) == ["profile_agent", "job_agent"]


def test_after_both_agents_goes_to_scorer():
    state = {"profile": SimpleNamespace(), "job": SimpleNamespace(is_valid_job_post=True)}
    assert route(state) == "scorer"


def test_bad_input_stops():
    assert route({"input_problem": "not a job"}) == END
