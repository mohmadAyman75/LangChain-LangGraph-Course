# Job Matcher — a minimal multi-agent project (LangGraph)

Reads a CV and a job post, extracts skills with two agents running in parallel,
then computes a gap report and a match score.

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate            # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env            # Mac/Linux: cp .env.example .env  -> then paste your GROQ_API_KEY
```

## Run
```bash
python main.py data/samples/sample_cv.txt data/samples/sample_job.txt
```

## Test (no API key needed: the tests do not call the LLM)
```bash
pytest -q
```

## Project structure
```
app/
  config.py        settings from .env
  llm.py           get_llm(role): which model each agent uses
  schemas.py       Pydantic contracts (LLM outputs)
  state.py         the shared graph state
  graph.py         builds the LangGraph graph (nodes + edges)
  agents/          one file per agent: run(state) -> dict
  tools/           plain Python helpers (no LLM)
  prompts/         prompt files (.md), versioned in Git
tests/             unit tests for tools and routing
main.py            command-line entry point
```

## How it works
supervisor -> profile_agent + job_agent (parallel) -> supervisor -> scorer -> supervisor -> END
