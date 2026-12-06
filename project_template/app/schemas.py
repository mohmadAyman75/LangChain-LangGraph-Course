"""Data contracts. Every schema an LLM fills inherits StrictBase (strict-safe for Groq)."""

from pydantic import BaseModel, ConfigDict, Field


class StrictBase(BaseModel):
    model_config = ConfigDict(extra="forbid")


class SkillsOut(StrictBase):
    skills: list[str] = Field(description="Short skill names, e.g. 'Python'")


class JobOut(StrictBase):
    is_valid_job_post: bool = Field(description="False if the text is not a real job description")
    title: str
    must_have: list[str] = Field(description="Required skills, one short name per item")
