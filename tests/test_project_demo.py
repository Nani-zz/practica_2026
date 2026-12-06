"""Проверки содержательной обработки каталога."""

import json
from pathlib import Path

import pytest

from src.project_demo import make_report


def test_report_counts_categories_and_writes_artifacts(tmp_path: Path) -> None:
    source = tmp_path / "sample.csv"
    source.write_text("category,item\nA,one\nB,two\nA,three\n", encoding="utf-8")
    output = tmp_path / "out"

    summary = make_report(source, output)

    assert summary["total"] == 3
    assert summary["unique_items"] == 3
    assert summary["categories"] == {"A": 2, "B": 1}
    assert (
        json.loads((output / "summary.json").read_text(encoding="utf-8"))["total"] == 3
    )
    assert "A: one" in (output / "report.md").read_text(encoding="utf-8")
    assert json.loads((output / "manifest.json").read_text(encoding="utf-8"))[
        "project"
    ] == ("ai-engineering-catalog-analyzer")


def test_rejects_empty_required_field(tmp_path: Path) -> None:
    source = tmp_path / "bad.csv"
    source.write_text("category,item\nA,\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Строка 2"):
        make_report(source, tmp_path / "out")


def test_rejects_missing_columns(tmp_path: Path) -> None:
    source = tmp_path / "bad.csv"
    source.write_text("name,value\na,b\n", encoding="utf-8")
    with pytest.raises(ValueError, match="столбцы"):
        make_report(source, tmp_path / "out")
