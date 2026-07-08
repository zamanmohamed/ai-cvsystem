"""Database document schema reference for stored analyses.

MongoDB is schemaless, but this module documents the structure of each
document in the ``analysis_history`` collection so the shape stays consistent.
"""

from datetime import datetime
from typing import Any, TypedDict


class AnalysisDocument(TypedDict):
    cv_text: str
    job_description: str
    result: dict[str, Any]
    created_at: datetime
