from fastapi import APIRouter, Depends

from app.api.deps import get_rag_service
from app.rag.schemas import EvalRequest, EvalResponse
from app.rag.service import RagService

router = APIRouter(tags=["eval"])


@router.post("/eval/rag", response_model=EvalResponse)
def run_rag_eval(
    payload: EvalRequest,
    service: RagService = Depends(get_rag_service),
) -> EvalResponse:
    return service.run_eval(payload)
