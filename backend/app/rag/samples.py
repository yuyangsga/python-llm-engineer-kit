from __future__ import annotations

from pathlib import Path

SAMPLES_DIR = Path(__file__).resolve().parents[2] / "samples" / "documents"


def load_sample_documents() -> list[tuple[str, str, str]]:
    documents: list[tuple[str, str, str]] = []
    for path in sorted(SAMPLES_DIR.glob("*.md")):
        documents.append((path.stem, "markdown", path.read_text(encoding="utf-8")))
    return documents
