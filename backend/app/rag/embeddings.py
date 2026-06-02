from __future__ import annotations

import hashlib
import json
import math
import re
from dataclasses import dataclass
from typing import Protocol
from urllib import request

from app.core.config import Settings

TOKEN_PATTERN = re.compile(r"[a-zA-Z0-9_]+|[\u4e00-\u9fff]+")


@dataclass(frozen=True)
class EmbeddingUsage:
    input_tokens: int
    provider: str
    model: str


@dataclass(frozen=True)
class EmbeddingResult:
    vectors: list[list[float]]
    usage: EmbeddingUsage


class EmbeddingProvider(Protocol):
    provider: str
    model: str

    def embed_texts(self, texts: list[str]) -> EmbeddingResult:
        ...


class DemoEmbeddingProvider:
    def __init__(self, provider: str = "openai-compatible-demo", model: str = "deterministic-hash-embedding") -> None:
        self.provider = provider
        self.model = model

    def embed_texts(self, texts: list[str]) -> EmbeddingResult:
        vectors = [_hash_embedding(text) for text in texts]
        usage = EmbeddingUsage(
            input_tokens=sum(len(tokenize(text)) for text in texts),
            provider=self.provider,
            model=self.model,
        )
        return EmbeddingResult(vectors=vectors, usage=usage)


class OpenAICompatibleEmbeddingProvider:
    def __init__(self, base_url: str, api_key: str, model: str) -> None:
        self.provider = "openai-compatible"
        self.model = model
        self._base_url = base_url.rstrip("/")
        self._api_key = api_key

    def embed_texts(self, texts: list[str]) -> EmbeddingResult:
        payload = json.dumps({"model": self.model, "input": texts}).encode("utf-8")
        req = request.Request(
            f"{self._base_url}/embeddings",
            data=payload,
            headers={
                "Authorization": f"Bearer {self._api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with request.urlopen(req, timeout=30) as response:
            raw = json.loads(response.read().decode("utf-8"))
        vectors = [item["embedding"] for item in raw.get("data", [])]
        usage_raw = raw.get("usage", {})
        usage = EmbeddingUsage(
            input_tokens=int(usage_raw.get("prompt_tokens", sum(len(tokenize(t)) for t in texts))),
            provider=self.provider,
            model=self.model,
        )
        return EmbeddingResult(vectors=vectors, usage=usage)


def build_embedding_provider(settings: Settings) -> EmbeddingProvider:
    if (
        settings.default_embedding_provider == "openai-compatible"
        and settings.openai_compatible_base_url
        and settings.openai_compatible_api_key
    ):
        return OpenAICompatibleEmbeddingProvider(
            base_url=settings.openai_compatible_base_url,
            api_key=settings.openai_compatible_api_key,
            model=settings.default_embedding_model,
        )
    return DemoEmbeddingProvider(provider=settings.default_embedding_provider)


def tokenize(text: str) -> list[str]:
    tokens: list[str] = []
    for raw in TOKEN_PATTERN.findall(text.lower()):
        if re.fullmatch(r"[\u4e00-\u9fff]+", raw):
            tokens.extend(raw)
            tokens.extend(raw[index : index + 2] for index in range(len(raw) - 1))
        else:
            tokens.append(raw)
    return tokens


def cosine_similarity(left: list[float], right: list[float]) -> float:
    dot = sum(a * b for a, b in zip(left, right))
    left_norm = math.sqrt(sum(a * a for a in left))
    right_norm = math.sqrt(sum(b * b for b in right))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return dot / (left_norm * right_norm)


def _hash_embedding(text: str, dimensions: int = 96) -> list[float]:
    vector = [0.0 for _ in range(dimensions)]
    for token in tokenize(text):
        digest = hashlib.sha256(token.encode("utf-8")).digest()
        index = int.from_bytes(digest[:2], "big") % dimensions
        sign = 1.0 if digest[2] % 2 == 0 else -1.0
        vector[index] += sign
    norm = math.sqrt(sum(value * value for value in vector))
    if norm == 0:
        return vector
    return [value / norm for value in vector]
