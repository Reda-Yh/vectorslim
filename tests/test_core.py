"""Automated tests for vectorslim."""

from pathlib import Path

from vectorslim.cli import main
from vectorslim.core import analyze_target


def test_analyze_target_scores_repo(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text("# Demo", encoding="utf-8")
    (tmp_path / "LICENSE").write_text("MIT", encoding="utf-8")
    (tmp_path / "app.py").write_text("print('ok')", encoding="utf-8")
    (tmp_path / "test_app.py").write_text("def test_ok(): assert True", encoding="utf-8")

    report = analyze_target(tmp_path)
    assert report.readiness_score == 100


def test_cli_scan(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text("# Demo", encoding="utf-8")
    assert main(["scan", str(tmp_path)]) == 0
