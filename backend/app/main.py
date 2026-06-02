from fastapi import FastAPI

from app.api import documents, evals, health, query
from app.core.config import get_settings
from app.rag.service import RagService
from app.rag.store import InMemoryRagStore


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title="Python LLM Engineer Kit - Enterprise RAG MVP",
        version="0.1.0",
        description="API-only RAG MVP with document ingestion, retrieval, citations, refusal, and eval.",
    )
    app.state.rag_service = RagService(settings=settings, store=InMemoryRagStore())

    app.include_router(health.router)
    app.include_router(documents.router)
    app.include_router(query.router)
    app.include_router(evals.router)
    return app


app = create_app()
