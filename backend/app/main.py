"""FastAPI application entry point."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import close_mongo_connection, connect_to_mongo
from app.models.request_models import HealthResponse
from app.routes import analysis_routes, history_routes


@asynccontextmanager
async def lifespan(app: FastAPI):
    connect_to_mongo()
    yield
    close_mongo_connection()


app = FastAPI(
    title="CV Q&A Assistant API",
    description=(
        "AI-Based CV Tailoring, Cover Letter and Interview Q&A Generator "
        "using Large Language Models and Prompt Engineering."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analysis_routes.router, prefix="/api", tags=["analysis"])
app.include_router(history_routes.router, prefix="/api", tags=["history"])


@app.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    return HealthResponse(status="ok", message="CV Q&A Assistant API is running")
