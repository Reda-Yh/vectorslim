"""Core engine for VectorSlim — Zero-Downtime Embedding Dimension & Cost Shrinker."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass
class AuditReport:
    """Structured repository analysis result."""

    target: str
    files_scanned: int
    python_files: int
    has_readme: bool
    has_tests: bool
    has_license: bool
    readiness_score: int
    recommendations: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def analyze_target(target_path: str | Path) -> AuditReport:
    """Analyze a target directory and compute an open-source readiness score."""
    root = Path(target_path)
    if not root.exists():
        raise FileNotFoundError(f"Target path not found: {root}")

    all_files = [
        p for p in root.rglob("*") if p.is_file() and ".venv" not in p.parts and ".git" not in p.parts
    ]
    py_files = [p for p in all_files if p.suffix == ".py"]
    has_readme = any(p.name.lower().startswith("readme") for p in all_files)
    has_tests = any("test" in p.name.lower() for p in py_files)
    has_license = (root / "LICENSE").exists()

    score = 20 + (30 if has_readme else 0) + (25 if has_tests else 0) + (15 if has_license else 0) + (10 if len(py_files) >= 2 else 0)
    recs: list[str] = []
    if not has_readme:
        recs.append("Add a conversion-optimized README.md with quickstart and demo.")
    if not has_tests:
        recs.append("Add automated pytest unit tests.")
    if not has_license:
        recs.append("Add an OSI-approved LICENSE file (MIT/Apache-2.0).")

    return AuditReport(
        target=str(root),
        files_scanned=len(all_files),
        python_files=len(py_files),
        has_readme=has_readme,
        has_tests=has_tests,
        has_license=has_license,
        readiness_score=min(score, 100),
        recommendations=recs,
    )
