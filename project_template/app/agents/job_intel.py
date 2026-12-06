"""Job agent: job text -> title + must-have skills (one structured LLM call)."""

from langchain_core.prompts import ChatPromptTemplate

from app.llm import get_llm
from app.prompts import load_prompt
from app.schemas import JobOut
from app.state import GraphState

prompt = ChatPromptTemplate.from_messages([("system", load_prompt("job_system.md")), ("human", "{job_text}")])


def run(state: GraphState) -> dict:
    chain = prompt | get_llm("fast").with_structured_output(JobOut, method="json_schema", strict=True)
    job = chain.invoke({"job_text": state["job_text"]})
    return {"job": job, "events": [f"job_agent: '{job.title}', {len(job.must_have)} must-have skills"]}
