from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache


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


@dataclass(frozen=True)
class Settings:
    app_env: str = os.getenv("APP_ENV", "local")
    demo_workspace_id: str = os.getenv("DEMO_WORKSPACE_ID", "demo")

    default_rag_provider: str = os.getenv("DEFAULT_RAG_PROVIDER", "anthropic")
    default_generation_model: str = os.getenv("DEFAULT_GENERATION_MODEL", "configured-default-model")
    default_embedding_provider: str = os.getenv("DEFAULT_EMBEDDING_PROVIDER", "openai-compatible")
    default_embedding_model: str = os.getenv("DEFAULT_EMBEDDING_MODEL", "configured-embedding-model")

    openai_compatible_base_url: str = os.getenv("OPENAI_COMPATIBLE_BASE_URL", "")
    openai_compatible_api_key: str = os.getenv("OPENAI_COMPATIBLE_API_KEY", "")
    anthropic_api_key: str = os.getenv("ANTHROPIC_API_KEY", "")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")

    retrieval_score_threshold: float = _float_env("RAG_RETRIEVAL_SCORE_THRESHOLD", 0.18)
    demo_provider_fallback: bool = _bool_env("RAG_DEMO_PROVIDER_FALLBACK", True)
    enable_cost_tracking: bool = _bool_env("ENABLE_COST_TRACKING", True)


@lru_cache
def get_settings() -> Settings:
    return Settings()
