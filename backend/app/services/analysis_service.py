"""Orchestration layer that runs the full analysis pipeline."""

from typing import Any

from app.database import save_analysis
from app.services.file_parser import extract_cv_text
from app.services.llm_service import (
    analyse_job_description,
    generate_cover_letter,
    generate_cv_suggestions,
    generate_interview_qa,
    match_cv_with_job,
)
from app.services.rag_service import retrieve_context

DISCLAIMER = "AI-generated content must be reviewed and edited by the user."


async def run_full_analysis(
    filename: str,
    file_bytes: bytes,
    job_description: str,
) -> dict[str, Any]:
    """Run the end-to-end analysis and persist the result."""
    cv_text = extract_cv_text(filename, file_bytes)

    job_analysis = await analyse_job_description(job_description)
    cv_match = await match_cv_with_job(cv_text, job_analysis)

    rag_context = retrieve_context(job_description)
    cv_suggestions = await generate_cv_suggestions(
        cv_text, job_description, cv_match, rag_context
    )
    cover_letter = await generate_cover_letter(
        cv_text, job_description, job_analysis, cv_match
    )
    interview_qa = await generate_interview_qa(cv_text, job_description, job_analysis)

    result: dict[str, Any] = {
        "job_analysis": job_analysis,
        "cv_match": cv_match,
        "cv_suggestions": cv_suggestions,
        "cover_letter": cover_letter,
        "interview_qa": interview_qa,
        "disclaimer": DISCLAIMER,
    }

    history_id = await save_analysis(cv_text, job_description, result)
    result["history_id"] = history_id
    return result


async def run_cover_letter_only(
    filename: str,
    file_bytes: bytes,
    job_description: str,
) -> dict[str, Any]:
    """Generate just the cover letter (still needs JD analysis + match)."""
    cv_text = extract_cv_text(filename, file_bytes)
    job_analysis = await analyse_job_description(job_description)
    cv_match = await match_cv_with_job(cv_text, job_analysis)
    cover_letter = await generate_cover_letter(
        cv_text, job_description, job_analysis, cv_match
    )
    return {"cover_letter": cover_letter}
