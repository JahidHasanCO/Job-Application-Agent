from langchain_openai import ChatOpenAI
from deepagents import create_deep_agent
from config.settings import settings
from .prompts import JOB_SEARCH_PROMPT, COVER_LETTER_PROMPT
from tools.search import internet_search


def build_agent():
    if not settings.OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY is not set in the environment.")

    llm = ChatOpenAI(
        model=settings.OPENAI_MODEL,
        temperature=settings.LLM_TEMPERATURE,
    )

    subagents = [
        {
            "name": "job-search-agent",
            "description": "Searches the web to find 5 relevant job postings and returns them in structured JSON format",
            "system_prompt": JOB_SEARCH_PROMPT,
            "tools": [internet_search],
        },
        {
            "name": "cover-letter-writer-agent",
            "description": "Writes personalized cover letters for each job posting found",
            "system_prompt": COVER_LETTER_PROMPT
        },
    ]

    return create_deep_agent(
        model=llm,
        subagents=subagents,
    )
