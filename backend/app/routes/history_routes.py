"""Routes for retrieving stored analysis history."""

from fastapi import APIRouter, HTTPException, status

from app.database import get_analysis, list_analyses

router = APIRouter()


@router.get("/history")
async def get_history():
    return await list_analyses()


@router.get("/history/{record_id}")
async def get_history_record(record_id: str):
    record = await get_analysis(record_id)
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Analysis record not found.",
        )
    return record
