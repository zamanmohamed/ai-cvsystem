"""Routes for running CV/job analysis and cover letter generation."""

from fastapi import APIRouter, File, Form, HTTPException, UploadFile, status

from app.config import settings
from app.services.analysis_service import run_cover_letter_only, run_full_analysis
from app.services.llm_service import LLMConfigError

router = APIRouter()

ALLOWED_EXTENSIONS = (".pdf", ".docx")
MIN_JD_LENGTH = 50


def _validate_inputs(cv_file: UploadFile, job_description: str) -> None:
    if not job_description or not job_description.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Job description cannot be empty.",
        )
    if len(job_description.strip()) < MIN_JD_LENGTH:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Job description must be at least {MIN_JD_LENGTH} characters.",
        )
    filename = (cv_file.filename or "").lower()
    if not filename.endswith(ALLOWED_EXTENSIONS):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported file type. Please upload a .pdf or .docx file.",
        )


async def _read_and_validate_file(cv_file: UploadFile) -> bytes:
    file_bytes = await cv_file.read()
    max_bytes = settings.max_upload_size_mb * 1024 * 1024
    if len(file_bytes) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file is empty.",
        )
    if len(file_bytes) > max_bytes:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File too large. Maximum size is {settings.max_upload_size_mb} MB.",
        )
    return file_bytes


@router.post("/analyse")
async def analyse_cv_job(
    cv_file: UploadFile = File(...),
    job_description: str = Form(...),
):
    _validate_inputs(cv_file, job_description)
    file_bytes = await _read_and_validate_file(cv_file)
    try:
        return await run_full_analysis(
            cv_file.filename or "cv", file_bytes, job_description
        )
    except LLMConfigError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc)
        ) from exc
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"The AI model returned an unexpected response: {exc}",
        ) from exc


@router.post("/generate-cover-letter")
async def generate_cover_letter_route(
    cv_file: UploadFile = File(...),
    job_description: str = Form(...),
):
    _validate_inputs(cv_file, job_description)
    file_bytes = await _read_and_validate_file(cv_file)
    try:
        return await run_cover_letter_only(
            cv_file.filename or "cv", file_bytes, job_description
        )
    except LLMConfigError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc)
        ) from exc
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"The AI model returned an unexpected response: {exc}",
        ) from exc
