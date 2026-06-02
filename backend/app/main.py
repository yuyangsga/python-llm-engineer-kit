from fastapi import FastAPI

from app.api import documents, evals, health, query
from app.core.config import Settings, get_settings
from app.rag.service import RagService
from app.rag.store import RagStore
from app.rag.store_factory import build_rag_store


def create_app(settings: Settings | None = None, store: RagStore | None = None) -> FastAPI:
    settings = settings or get_settings()
    app = FastAPI(
        title="Python LLM Engineer Kit - Enterprise RAG MVP",
        version="0.1.0",
        description="API-only RAG MVP with document ingestion, retrieval, citations, refusal, and eval.",
    )
    app.state.rag_service = RagService(settings=settings, store=store or build_rag_store(settings))

    app.include_router(health.router)
    app.include_router(documents.router)
    app.include_router(query.router)
    app.include_router(evals.router)
    return app


app = create_app()
