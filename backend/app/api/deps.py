from fastapi import Request

from app.rag.service import RagService


def get_rag_service(request: Request) -> RagService:
    return request.app.state.rag_service
