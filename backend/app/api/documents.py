from fastapi import APIRouter, Depends, File, Form, UploadFile

from app.api.deps import get_rag_service
from app.rag.schemas import (
    DocumentCreateRequest,
    DocumentCreateResponse,
    DocumentListResponse,
    DocumentStatusResponse,
)
from app.rag.service import RagService

router = APIRouter(tags=["documents"])


@router.post("/documents", response_model=DocumentCreateResponse)
def create_document(
    payload: DocumentCreateRequest,
    service: RagService = Depends(get_rag_service),
) -> DocumentCreateResponse:
    return service.ingest_document(
        title=payload.title,
        source_type=payload.source_type,
        content=payload.content,
        source_uri=payload.source_uri,
    )


@router.post("/documents/upload", response_model=DocumentCreateResponse)
async def upload_document(
    title: str = Form(...),
    source_type: str = Form(...),
    file: UploadFile = File(...),
    service: RagService = Depends(get_rag_service),
) -> DocumentCreateResponse:
    raw = await file.read()
    content = raw.decode("utf-8", errors="replace")
    return service.ingest_document(
        title=title,
        source_type=source_type,
        content=content,
        source_uri=file.filename,
    )


@router.get("/documents/{document_id}/status", response_model=DocumentStatusResponse)
def document_status(
    document_id: str,
    service: RagService = Depends(get_rag_service),
) -> DocumentStatusResponse:
    return service.get_document_status(document_id)


@router.get("/documents", response_model=DocumentListResponse)
def list_documents(service: RagService = Depends(get_rag_service)) -> DocumentListResponse:
    return service.list_documents()


@router.post("/documents/seed-samples", response_model=DocumentListResponse)
def seed_sample_documents(service: RagService = Depends(get_rag_service)) -> DocumentListResponse:
    service.seed_sample_documents()
    return service.list_documents()
