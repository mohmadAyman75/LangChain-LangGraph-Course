"""Profile agent: CV text -> list of skills (one structured LLM call)."""

from langchain_core.prompts import ChatPromptTemplate

from app.llm import get_llm
from app.prompts import load_prompt
from app.schemas import SkillsOut
from app.state import GraphState

prompt = ChatPromptTemplate.from_messages([("system", load_prompt("profile_system.md")), ("human", "{cv_text}")])


def run(state: GraphState) -> dict:
    chain = prompt | get_llm("fast").with_structured_output(SkillsOut, method="json_schema", strict=True)
    profile = chain.invoke({"cv_text": state["cv_text"]})
    return {"profile": profile, "events": [f"profile_agent: {len(profile.skills)} skills"]}
