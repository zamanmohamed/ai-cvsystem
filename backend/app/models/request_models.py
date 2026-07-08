"""Pydantic request/response models for the API."""

from typing import Any, Optional

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str
    message: str


class JobAnalysis(BaseModel):
    job_title: str = ""
    technical_skills: list[str] = Field(default_factory=list)
    soft_skills: list[str] = Field(default_factory=list)
    responsibilities: list[str] = Field(default_factory=list)
    required_experience: str = ""
    qualifications: list[str] = Field(default_factory=list)
    important_keywords: list[str] = Field(default_factory=list)


class CVMatch(BaseModel):
    matching_skills: list[str] = Field(default_factory=list)
    missing_skills: list[str] = Field(default_factory=list)
    relevant_experience: list[str] = Field(default_factory=list)
    weak_areas: list[str] = Field(default_factory=list)
    match_percentage: int = 0
    explanation: str = ""


class CVSuggestions(BaseModel):
    improved_professional_summary: str = ""
    improved_skills_section: list[str] = Field(default_factory=list)
    improved_experience_bullets: list[str] = Field(default_factory=list)
    missing_skill_learning_suggestions: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)


class CoverLetter(BaseModel):
    subject_line: str = ""
    greeting: str = "Dear Hiring Manager,"
    opening_paragraph: str = ""
    body_paragraph_1: str = ""
    body_paragraph_2: str = ""
    closing_paragraph: str = ""
    full_cover_letter: str = ""
    key_points_used: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)


class InterviewQuestion(BaseModel):
    question: str = ""
    answer_guidance: str = ""
    type: str = "Technical"
    difficulty: str = "Medium"


class AnalysisResult(BaseModel):
    job_analysis: JobAnalysis
    cv_match: CVMatch
    cv_suggestions: CVSuggestions
    cover_letter: CoverLetter
    interview_qa: list[InterviewQuestion] = Field(default_factory=list)
    disclaimer: str = ""
    history_id: Optional[str] = None


class CoverLetterResponse(BaseModel):
    cover_letter: CoverLetter


class HistoryItem(BaseModel):
    id: str
    job_description_preview: str = ""
    created_at: Optional[str] = None
    result: Optional[dict[str, Any]] = None
