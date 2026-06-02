from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class EvalCase:
    id: str
    question: str
    expected_answer: str
    expected_document: str
    expected_chunk_hint: str
    answerable: bool
    difficulty: str
    notes: str


def load_eval_cases(dataset_path: str) -> list[EvalCase]:
    path = Path(dataset_path)
    if not path.exists():
        raise FileNotFoundError(dataset_path)
    cases: list[EvalCase] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            cases.append(
                EvalCase(
                    id=row["id"],
                    question=row["question"],
                    expected_answer=row["expected_answer"],
                    expected_document=row["expected_document"],
                    expected_chunk_hint=row["expected_chunk_hint"],
                    answerable=row["answerable"].strip().lower() == "true",
                    difficulty=row.get("difficulty", ""),
                    notes=row.get("notes", ""),
                )
            )
    return cases
