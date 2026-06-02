from __future__ import annotations

from dataclasses import dataclass

from app.rag.embeddings import cosine_similarity, tokenize
from app.rag.store import ChunkRecord

QUERY_STOPWORDS = {
    "项",
    "目",
    "项目",
    "里",
    "是",
    "否",
    "是否",
    "说",
    "明",
    "说明",
    "了",
    "的",
    "有",
    "哪",
    "些",
    "哪些",
    "什",
    "么",
    "什么",
    "为",
    "为什么",
    "怎",
    "怎么",
    "系",
    "统",
    "系统",
    "生",
    "产",
    "生产",
    "部",
    "署",
    "部署",
}


@dataclass(frozen=True)
class RetrievedChunk:
    chunk: ChunkRecord
    score: float


def retrieve_top_k(
    chunks: list[ChunkRecord],
    query_embedding: list[float],
    query_text: str,
    top_k: int,
) -> list[RetrievedChunk]:
    ranked = [
        RetrievedChunk(
            chunk=chunk,
            score=_combined_score(
                vector_score=cosine_similarity(query_embedding, chunk.embedding),
                lexical_score=_lexical_coverage(query_text, f"{chunk.title_path} {chunk.content}"),
            ),
        )
        for chunk in chunks
    ]
    ranked.sort(key=lambda item: item.score, reverse=True)
    return ranked[:top_k]


def _lexical_coverage(query: str, content: str) -> float:
    query_tokens = {token for token in tokenize(query) if token not in QUERY_STOPWORDS}
    if not query_tokens:
        return 0.0
    content_tokens = set(tokenize(content))
    return len(query_tokens.intersection(content_tokens)) / len(query_tokens)


def _combined_score(vector_score: float, lexical_score: float) -> float:
    return round((0.25 * vector_score) + (0.75 * lexical_score), 6)
