"""Async MongoDB connection and helpers using motor."""

from datetime import datetime, timezone
from typing import Any, Optional

from bson import ObjectId
from bson.errors import InvalidId
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from app.config import settings

_client: Optional[AsyncIOMotorClient] = None
_db: Optional[AsyncIOMotorDatabase] = None

ANALYSIS_COLLECTION = "analysis_history"


def connect_to_mongo() -> None:
    """Initialise the global MongoDB client and database handles."""
    global _client, _db
    if _client is None:
        _client = AsyncIOMotorClient(settings.mongo_uri)
        _db = _client[settings.mongo_db_name]


def close_mongo_connection() -> None:
    """Close the MongoDB client."""
    global _client, _db
    if _client is not None:
        _client.close()
        _client = None
        _db = None


def get_database() -> AsyncIOMotorDatabase:
    """Return the active database, connecting lazily if needed."""
    if _db is None:
        connect_to_mongo()
    assert _db is not None
    return _db


def _serialize(document: dict[str, Any]) -> dict[str, Any]:
    """Convert Mongo document into a JSON-serialisable dict."""
    if not document:
        return document
    doc = dict(document)
    if "_id" in doc:
        doc["id"] = str(doc.pop("_id"))
    created = doc.get("created_at")
    if isinstance(created, datetime):
        doc["created_at"] = created.isoformat()
    return doc


async def save_analysis(cv_text: str, job_description: str, result: dict[str, Any]) -> str:
    """Persist an analysis record and return its string id."""
    db = get_database()
    document = {
        "cv_text": cv_text,
        "job_description": job_description,
        "result": result,
        "created_at": datetime.now(timezone.utc),
    }
    insert_result = await db[ANALYSIS_COLLECTION].insert_one(document)
    return str(insert_result.inserted_id)


async def list_analyses(limit: int = 50) -> list[dict[str, Any]]:
    """Return a summary list of stored analyses, newest first."""
    db = get_database()
    cursor = db[ANALYSIS_COLLECTION].find(
        {},
        {
            "job_description": 1,
            "created_at": 1,
            "result.job_analysis.job_title": 1,
            "result.cv_match.match_percentage": 1,
        },
    ).sort("created_at", -1).limit(limit)

    records: list[dict[str, Any]] = []
    async for doc in cursor:
        serialised = _serialize(doc)
        job_desc = serialised.get("job_description", "") or ""
        serialised["job_description_preview"] = job_desc[:160]
        records.append(serialised)
    return records


async def get_analysis(record_id: str) -> Optional[dict[str, Any]]:
    """Fetch a single full analysis record by id."""
    db = get_database()
    try:
        object_id = ObjectId(record_id)
    except (InvalidId, TypeError):
        return None
    document = await db[ANALYSIS_COLLECTION].find_one({"_id": object_id})
    if document is None:
        return None
    return _serialize(document)
