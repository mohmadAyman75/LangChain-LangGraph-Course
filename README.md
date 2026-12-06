# LangChain & LangGraph: From Zero to a Multi-Agent App

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.x-green)
![LangGraph](https://img.shields.io/badge/LangGraph-1.x-purple)
![Groq](https://img.shields.io/badge/LLM-Groq%20(free)-orange)

A **step-by-step, beginner-friendly course** in 7 Jupyter notebooks.
You start with your first call to an AI model and finish by building a small **multi-agent app**
that reads a CV and a job post, then tells you how well they match.

> Everything runs on the **free** Groq API. No credit card needed.

---

## What you will build

A mini version of **CareerCrew**: a team of AI agents that work together to compare a CV with a job post.

![CareerCrew architecture](images/careercrew_architecture.png)

## Who is this for?

- You know **basic Python** (variables, functions, lists, dictionaries).
- You are **new to LLMs, LangChain, or LangGraph**.
- You learn best by **running code** and seeing the result.

## Key words, explained simply

| Word | What it means |
|---|---|
| **LLM** | A large language model, the "AI brain" that reads text and writes an answer. |
| **Prompt** | The instructions and text you send to the LLM. |
| **Chain** | Steps connected together: prompt → LLM → clean the output. |
| **Structured output** | Asking the LLM to answer in a fixed format (like a Python object) instead of free text. |
| **Tool** | A normal Python function the LLM is allowed to call (for example, to compute a score). |
| **Agent** | An LLM that decides by itself which tools to use, step by step. |
| **Graph (LangGraph)** | A map of steps (**nodes**) connected by arrows (**edges**), sharing one memory (**state**). |
| **Multi-agent** | Several agents, each with one job, working together in one graph. |

## Learning path (follow the notebooks in order)

| # | Notebook | What you learn | Time |
|---|---|---|---|
| 01 | [`01_langchain_basics_chat_models`](01_langchain_basics_chat_models.ipynb) | Setup, your first LLM call, messages, streaming, why LLMs have no memory | 45 min |
| 02 | [`02_prompts_and_chains`](02_prompts_and_chains.ipynb) | Prompt templates, saving prompts in files, chaining steps with `\|` | 45 min |
| 03 | [`03_structured_output_pydantic`](03_structured_output_pydantic.ipynb) | Get clean Python objects from the LLM with Pydantic, compute a match score | 1 h |
| 04 | [`04_tools_and_agents`](04_tools_and_agents.ipynb) | Write tools with `@tool`, build the agent loop by hand, then with `create_agent` | 1 h |
| 05 | [`05_langgraph_basics`](05_langgraph_basics.ipynb) | State, nodes, edges, if/else routing, loops, running steps in parallel, memory | 1.5 h |
| 06 | [`06_multi_agent_mini_careercrew`](06_multi_agent_mini_careercrew.ipynb) | A supervisor agent, a writer ↔ critic loop, asking a human before continuing | 2 h |
| 07 | [`07_agentic_project_structure`](07_agentic_project_structure.ipynb) | How to turn notebooks into a real project with folders, config, and tests | 1 h |

**Total: about 8 hours.**

## Quick start

**1. Get the code**
```bash
git clone https://github.com/mohmadAyman75/LangChain-LangGraph-Course.git
cd LangChain-LangGraph-Course
```

**2. Create a virtual environment and install the packages**
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Mac / Linux
pip install -r requirements.txt
```

**3. Get a free API key**
Sign up at [console.groq.com/keys](https://console.groq.com/keys) and create a key.

**4. Add your key**
Copy `.env.example` to a new file called `.env`, then paste your key:
```
GROQ_API_KEY=your_key_here
```
> `.env` is ignored by Git, so your key will never be uploaded.

**5. Start learning**
Open `01_langchain_basics_chat_models.ipynb` in VS Code or Jupyter (`jupyter lab`),
select the `.venv` kernel, and run the cells from top to bottom.

## Run the final project

The folder [`project_template/`](project_template/) is a small, real multi-agent project (built in notebook 07).

```bash
cd project_template
pip install -r requirements.txt
copy .env.example .env          # Mac / Linux: cp .env.example .env  (then add your key)

python main.py data/samples/sample_cv.txt data/samples/sample_job.txt
```

How it works:
```
supervisor → profile agent + job agent (in parallel) → supervisor → scorer → supervisor → END
```

Run the tests (no API key needed):
```bash
pytest -q
```

## Folder structure

```
LangChain-LangGraph-Course/
├── 01 ... 07 notebooks   the lessons, in order
├── data/                 a sample CV and job post (fake data, no real people)
├── images/               diagrams used in the notebooks
├── prompts/              prompt files (created in notebook 02)
├── project_template/     the final runnable multi-agent project
├── requirements.txt      Python packages to install
└── .env.example          copy to .env and add your API key
```

## Common problems

| Problem | Fix |
|---|---|
| `429 Too Many Requests` | The free plan allows about 8,000 tokens per minute. Wait one minute and run the cell again. |
| `GROQ_API_KEY` not found | Make sure the file is named exactly `.env` (not `.env.txt`) and is in the project folder. |
| Graph picture does not show | Drawing graphs uses the internet (mermaid.ink). Offline, the notebook prints Mermaid text: paste it into [mermaid.live](https://mermaid.live/). |

## Models used

- `openai/gpt-oss-20b`: fast model for most agents
- `openai/gpt-oss-120b`: bigger model for writing

Both are served free by [Groq](https://groq.com/).

## Author

**Mohamed Ayman**: [GitHub @mohmadAyman75](https://github.com/mohmadAyman75)

Built as part of the **DEPI** (Digital Egypt Pioneers Initiative) program, close to the CareerCrew graduation project.
If this course helped you, please give it a ⭐!
