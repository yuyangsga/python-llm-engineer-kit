from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Protocol
from urllib import request

from app.core.config import Settings
from app.rag.embeddings import tokenize
from app.rag.retriever import RetrievedChunk


@dataclass(frozen=True)
class AnswerUsage:
    input_tokens: int
    output_tokens: int
    estimated_cost: float = 0.0


@dataclass(frozen=True)
class AnswerResult:
    text: str
    usage: AnswerUsage
    provider: str
    model: str


class AnswerProvider(Protocol):
    provider: str
    model: str

    def generate(self, question: str, contexts: list[RetrievedChunk]) -> AnswerResult:
        ...


class DemoAnswerProvider:
    def __init__(self, provider: str, model: str = "deterministic-context-answer") -> None:
        self.provider = provider
        self.model = model

    def generate(self, question: str, contexts: list[RetrievedChunk]) -> AnswerResult:
        snippets = _select_snippets(question, contexts)
        if not snippets:
            text = "资料不足，无法基于当前知识库回答这个问题。"
        else:
            joined = " ".join(snippets)
            text = f"基于当前知识库：{joined}"
        usage = AnswerUsage(
            input_tokens=len(tokenize(question)) + sum(len(tokenize(item.chunk.content)) for item in contexts),
            output_tokens=len(tokenize(text)),
            estimated_cost=0.0,
        )
        return AnswerResult(text=text, usage=usage, provider=self.provider, model=self.model)


class OpenAIResponsesAnswerProvider:
    def __init__(self, api_key: str, model: str) -> None:
        self.provider = "openai"
        self.model = model
        self._api_key = api_key

    def generate(self, question: str, contexts: list[RetrievedChunk]) -> AnswerResult:
        prompt = _build_prompt(question, contexts)
        payload = json.dumps({"model": self.model, "input": prompt}).encode("utf-8")
        req = request.Request(
            "https://api.openai.com/v1/responses",
            data=payload,
            headers={"Authorization": f"Bearer {self._api_key}", "Content-Type": "application/json"},
            method="POST",
        )
        with request.urlopen(req, timeout=60) as response:
            raw = json.loads(response.read().decode("utf-8"))
        text = raw.get("output_text") or _extract_openai_output_text(raw)
        usage_raw = raw.get("usage", {})
        usage = AnswerUsage(
            input_tokens=int(usage_raw.get("input_tokens", len(tokenize(prompt)))),
            output_tokens=int(usage_raw.get("output_tokens", len(tokenize(text)))),
            estimated_cost=0.0,
        )
        return AnswerResult(text=text, usage=usage, provider=self.provider, model=self.model)


class AnthropicMessagesAnswerProvider:
    def __init__(self, api_key: str, model: str) -> None:
        self.provider = "anthropic"
        self.model = model
        self._api_key = api_key

    def generate(self, question: str, contexts: list[RetrievedChunk]) -> AnswerResult:
        prompt = _build_prompt(question, contexts)
        payload = json.dumps(
            {
                "model": self.model,
                "max_tokens": 800,
                "messages": [{"role": "user", "content": prompt}],
            }
        ).encode("utf-8")
        req = request.Request(
            "https://api.anthropic.com/v1/messages",
            data=payload,
            headers={
                "x-api-key": self._api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with request.urlopen(req, timeout=60) as response:
            raw = json.loads(response.read().decode("utf-8"))
        text = "".join(block.get("text", "") for block in raw.get("content", []) if block.get("type") == "text")
        usage_raw = raw.get("usage", {})
        usage = AnswerUsage(
            input_tokens=int(usage_raw.get("input_tokens", len(tokenize(prompt)))),
            output_tokens=int(usage_raw.get("output_tokens", len(tokenize(text)))),
            estimated_cost=0.0,
        )
        return AnswerResult(text=text, usage=usage, provider=self.provider, model=self.model)


def build_answer_provider(settings: Settings, provider: str | None, model: str | None) -> AnswerProvider:
    selected_provider = provider or settings.default_rag_provider
    selected_model = model or settings.default_generation_model
    if selected_provider == "openai" and settings.openai_api_key:
        return OpenAIResponsesAnswerProvider(api_key=settings.openai_api_key, model=selected_model)
    if selected_provider == "anthropic" and settings.anthropic_api_key:
        return AnthropicMessagesAnswerProvider(api_key=settings.anthropic_api_key, model=selected_model)
    return DemoAnswerProvider(provider=selected_provider, model=selected_model)


def _build_prompt(question: str, contexts: list[RetrievedChunk]) -> str:
    context_text = "\n\n".join(
        f"[{item.chunk.document_id}:{item.chunk.id}] {item.chunk.content}" for item in contexts
    )
    return (
        "你是企业知识库问答助手。只能基于检索上下文回答，关键结论必须带引用。\n\n"
        f"问题：\n{question}\n\n"
        f"检索上下文：\n{context_text}\n\n"
        "请输出简洁答案和引用。若资料不足，明确拒答。"
    )


def _select_snippets(question: str, contexts: list[RetrievedChunk]) -> list[str]:
    query_tokens = set(tokenize(question))
    snippets: list[str] = []
    for item in contexts[:3]:
        sentences = _split_sentences(item.chunk.content)
        best = max(sentences, key=lambda sentence: len(query_tokens.intersection(tokenize(sentence))), default="")
        if best:
            snippets.append(f"{best.strip()} [{item.chunk.document_id}:{item.chunk.id}]")
    return snippets


def _split_sentences(text: str) -> list[str]:
    pieces = text.replace("。", ".").replace("；", ".").replace("，", ",").split(".")
    return [piece.strip() for piece in pieces if piece.strip()]


def _extract_openai_output_text(raw: dict) -> str:
    output = raw.get("output", [])
    parts: list[str] = []
    for item in output:
        for content in item.get("content", []):
            if content.get("type") in {"output_text", "text"}:
                parts.append(content.get("text", ""))
    return "".join(parts)
