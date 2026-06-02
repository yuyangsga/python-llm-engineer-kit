from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def make_client() -> TestClient:
    return TestClient(create_app(settings=Settings(rag_store_backend="memory")))


def test_health_check() -> None:
    client = make_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_document_ingestion_and_status() -> None:
    client = make_client()

    response = client.post(
        "/documents",
        json={
            "title": "RAG notes",
            "source_type": "markdown",
            "content": "# RAG\n\nRAG answers must include citations with document_id and chunk_id.",
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "indexed"
    assert body["chunks"] >= 1

    status_response = client.get(f"/documents/{body['document_id']}/status")
    assert status_response.status_code == 200
    assert status_response.json()["chunks"] == body["chunks"]


def test_query_returns_citations_for_answerable_question() -> None:
    client = make_client()
    seed_response = client.post("/documents/seed-samples")
    assert seed_response.status_code == 200

    response = client.post(
        "/query",
        json={"question": "citation 必须包含哪些定位信息", "top_k": 5, "rerank": False},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["answer_status"] == "answered"
    assert body["citations"]
    assert body["usage"]["input_tokens"] > 0
    assert body["trace_id"].startswith("trace_")


def test_query_refuses_unanswerable_question() -> None:
    client = make_client()
    client.post("/documents/seed-samples")

    response = client.post(
        "/query",
        json={"question": "项目里是否说明了支付系统实现", "top_k": 5, "rerank": False},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["answer_status"] == "refused"
    assert not body["citations"]


def test_rerank_is_reserved_for_later() -> None:
    client = make_client()

    response = client.post(
        "/query",
        json={"question": "RAG 是什么", "top_k": 5, "rerank": True},
    )

    assert response.status_code == 422
    assert response.json()["detail"]["error"]["type"] == "invalid_request"


def test_eval_runs_against_sample_dataset() -> None:
    client = make_client()

    response = client.post("/eval/rag", json={"seed_samples": True})

    assert response.status_code == 200
    body = response.json()
    assert body["items"] == 30
    assert "citation_hit_rate" in body
    assert "refusal_quality" in body
