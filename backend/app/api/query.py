from fastapi import APIRouter, Depends

from app.api.deps import get_rag_service
from app.rag.schemas import QueryRequest, QueryResponse
from app.rag.service import RagService

router = APIRouter(tags=["query"])


@router.post("/query", response_model=QueryResponse)
def query_knowledge_base(
    payload: QueryRequest,
    service: RagService = Depends(get_rag_service),
) -> QueryResponse:
    return service.query(payload)
