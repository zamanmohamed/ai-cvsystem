"""LangChain + OpenAI service layer.

Each function sends a structured prompt to the LLM and returns parsed JSON.
The LLM is configured to return JSON objects; we also defensively parse the
output in case the model wraps it in markdown fences or extra text.
"""

import json
import re
from functools import lru_cache
from typing import Any

from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

from app.config import settings
from app.prompts.cover_letter_prompt import COVER_LETTER_PROMPT
from app.prompts.cv_improvement_prompt import CV_IMPROVEMENT_PROMPT
from app.prompts.cv_matching_prompt import CV_MATCHING_PROMPT
from app.prompts.interview_qa_prompt import INTERVIEW_QA_PROMPT
from app.prompts.jd_analysis_prompt import JD_ANALYSIS_PROMPT
from app.utils.text_cleaner import truncate


class LLMConfigError(RuntimeError):
    """Raised when the LLM is not configured (missing API key)."""


@lru_cache
def _get_object_llm() -> ChatOpenAI:
    """Chat model configured to return a JSON object."""
    if not settings.openai_api_key:
        raise LLMConfigError("OPENAI_API_KEY is not set. Add it to backend/.env.")
    return ChatOpenAI(
        model=settings.openai_model,
        temperature=settings.openai_temperature,
        api_key=settings.openai_api_key,
        model_kwargs={"response_format": {"type": "json_object"}},
    )


@lru_cache
def _get_text_llm() -> ChatOpenAI:
    """Chat model without forced JSON object (used for JSON arrays)."""
    if not settings.openai_api_key:
        raise LLMConfigError("OPENAI_API_KEY is not set. Add it to backend/.env.")
    return ChatOpenAI(
        model=settings.openai_model,
        temperature=settings.openai_temperature,
        api_key=settings.openai_api_key,
    )


def _extract_json(raw: str) -> Any:
    """Best-effort parse of a JSON value from an LLM response."""
    raw = raw.strip()
    # Strip markdown code fences if present.
    fence = re.match(r"^```(?:json)?\s*(.*?)\s*```$", raw, re.DOTALL)
    if fence:
        raw = fence.group(1).strip()

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        pass

    # Fall back to grabbing the first {...} or [...] block.
    for opener, closer in (("{", "}"), ("[", "]")):
        start = raw.find(opener)
        end = raw.rfind(closer)
        if start != -1 and end != -1 and end > start:
            try:
                return json.loads(raw[start : end + 1])
            except json.JSONDecodeError:
                continue
    raise ValueError("LLM did not return valid JSON.")


async def _invoke_object(prompt: str) -> dict[str, Any]:
    llm = _get_object_llm()
    response = await llm.ainvoke([HumanMessage(content=prompt)])
    parsed = _extract_json(str(response.content))
    if not isinstance(parsed, dict):
        raise ValueError("Expected a JSON object from the LLM.")
    return parsed


async def _invoke_array(prompt: str) -> list[Any]:
    llm = _get_text_llm()
    response = await llm.ainvoke([HumanMessage(content=prompt)])
    parsed = _extract_json(str(response.content))
    if isinstance(parsed, dict):
        # Some models wrap arrays in a top-level key.
        for value in parsed.values():
            if isinstance(value, list):
                return value
        raise ValueError("Expected a JSON array from the LLM.")
    if not isinstance(parsed, list):
        raise ValueError("Expected a JSON array from the LLM.")
    return parsed


async def analyse_job_description(job_description: str) -> dict:
    prompt = JD_ANALYSIS_PROMPT.format(job_description=truncate(job_description))
    return await _invoke_object(prompt)


async def match_cv_with_job(cv_text: str, job_analysis: dict) -> dict:
    prompt = CV_MATCHING_PROMPT.format(
        cv_text=truncate(cv_text),
        job_analysis=json.dumps(job_analysis, ensure_ascii=False),
    )
    return await _invoke_object(prompt)


async def generate_cv_suggestions(
    cv_text: str,
    job_description: str,
    cv_match: dict,
    rag_context: str = "",
) -> dict:
    context_block = (
        f"Relevant guidance from the knowledge base:\n{rag_context}"
        if rag_context
        else ""
    )
    prompt = CV_IMPROVEMENT_PROMPT.format(
        cv_text=truncate(cv_text),
        job_description=truncate(job_description),
        cv_match=json.dumps(cv_match, ensure_ascii=False),
        context_block=context_block,
    )
    return await _invoke_object(prompt)


async def generate_cover_letter(
    cv_text: str,
    job_description: str,
    job_analysis: dict,
    cv_match: dict,
) -> dict:
    prompt = COVER_LETTER_PROMPT.format(
        cv_text=truncate(cv_text),
        job_description=truncate(job_description),
        job_analysis=json.dumps(job_analysis, ensure_ascii=False),
        cv_match=json.dumps(cv_match, ensure_ascii=False),
    )
    return await _invoke_object(prompt)


async def generate_interview_qa(
    cv_text: str,
    job_description: str,
    job_analysis: dict,
) -> list:
    prompt = INTERVIEW_QA_PROMPT.format(
        cv_text=truncate(cv_text),
        job_description=truncate(job_description),
        job_analysis=json.dumps(job_analysis, ensure_ascii=False),
    )
    return await _invoke_array(prompt)
