from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ParsedChunk:
    chunk_index: int
    title_path: str
    content: str
    token_count: int


def count_tokens(text: str) -> int:
    return len(text.split())


def chunk_text(text: str, max_chars: int = 900, overlap_chars: int = 120) -> list[ParsedChunk]:
    chunks: list[ParsedChunk] = []
    current_title = "Untitled"
    buffer: list[str] = []

    def flush_buffer() -> None:
        nonlocal buffer
        if not buffer:
            return
        raw = "\n".join(buffer).strip()
        buffer = []
        if not raw:
            return
        for part in _split_long_text(raw, max_chars=max_chars, overlap_chars=overlap_chars):
            chunks.append(
                ParsedChunk(
                    chunk_index=len(chunks),
                    title_path=current_title,
                    content=part,
                    token_count=count_tokens(part),
                )
            )

    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            flush_buffer()
            current_title = stripped.lstrip("#").strip() or current_title
            continue
        if not stripped:
            flush_buffer()
            continue
        buffer.append(stripped)
        if len("\n".join(buffer)) >= max_chars:
            flush_buffer()
    flush_buffer()

    if not chunks and text.strip():
        chunks.append(
            ParsedChunk(
                chunk_index=0,
                title_path=current_title,
                content=text.strip(),
                token_count=count_tokens(text),
            )
        )
    return chunks


def _split_long_text(text: str, max_chars: int, overlap_chars: int) -> list[str]:
    if len(text) <= max_chars:
        return [text]

    parts: list[str] = []
    start = 0
    while start < len(text):
        end = min(start + max_chars, len(text))
        part = text[start:end].strip()
        if part:
            parts.append(part)
        if end == len(text):
            break
        start = max(0, end - overlap_chars)
    return parts
