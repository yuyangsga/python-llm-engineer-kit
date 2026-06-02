from __future__ import annotations

import os
from dataclasses import dataclass, field
from functools import lru_cache


def _env(name: str, default: str) -> str:
    return os.getenv(name, default)


def _bool_env(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.lower() in {"1", "true", "yes", "on"}


def _float_env(name: str, default: float) -> float:
    value = os.getenv(name)
    if value is None:
        return default
    try:
        return float(value)
    except ValueError:
        return default


def _int_env(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return default


@dataclass(frozen=True)
class Settings:
    app_env: str = field(default_factory=lambda: _env("APP_ENV", "local"))
    demo_workspace_id: str = field(default_factory=lambda: _env("DEMO_WORKSPACE_ID", "demo"))

    default_rag_provider: str = field(default_factory=lambda: _env("DEFAULT_RAG_PROVIDER", "anthropic"))
    default_generation_model: str = field(default_factory=lambda: _env("DEFAULT_GENERATION_MODEL", "configured-default-model"))
    default_embedding_provider: str = field(default_factory=lambda: _env("DEFAULT_EMBEDDING_PROVIDER", "openai-compatible"))
    default_embedding_model: str = field(default_factory=lambda: _env("DEFAULT_EMBEDDING_MODEL", "configured-embedding-model"))

    openai_compatible_base_url: str = field(default_factory=lambda: _env("OPENAI_COMPATIBLE_BASE_URL", ""))
    openai_compatible_api_key: str = field(default_factory=lambda: _env("OPENAI_COMPATIBLE_API_KEY", ""))
    anthropic_api_key: str = field(default_factory=lambda: _env("ANTHROPIC_API_KEY", ""))
    openai_api_key: str = field(default_factory=lambda: _env("OPENAI_API_KEY", ""))

    database_url: str = field(
        default_factory=lambda: _env("DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/llm_kit")
    )
    rag_store_backend: str = field(default_factory=lambda: _env("RAG_STORE_BACKEND", "memory"))
    rag_embedding_dimensions: int = field(default_factory=lambda: _int_env("RAG_EMBEDDING_DIMENSIONS", 96))

    retrieval_score_threshold: float = field(default_factory=lambda: _float_env("RAG_RETRIEVAL_SCORE_THRESHOLD", 0.18))
    demo_provider_fallback: bool = field(default_factory=lambda: _bool_env("RAG_DEMO_PROVIDER_FALLBACK", True))
    enable_cost_tracking: bool = field(default_factory=lambda: _bool_env("ENABLE_COST_TRACKING", True))


@lru_cache
def get_settings() -> Settings:
    return Settings()
