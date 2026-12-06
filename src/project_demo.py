"""Анализатор каталога AI Engineering из CSV в проверяемый отчет."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

REQUIRED_COLUMNS = {"category", "item"}


def make_report(source: Path, output: Path) -> dict:
    """Проверить каталог, посчитать категории и сохранить отчет и сводку."""
    with source.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not REQUIRED_COLUMNS.issubset(reader.fieldnames or []):
            raise ValueError("CSV должен содержать столбцы category и item")
        records = list(reader)

    if not records:
        raise ValueError("Входной CSV пуст")

    for index, row in enumerate(records, start=2):
        category = (row.get("category") or "").strip()
        item = (row.get("item") or "").strip()
        if not category or not item:
            raise ValueError(f"Строка {index}: category и item не должны быть пустыми")
        row["category"], row["item"] = category, item

    counters = Counter(row["category"] for row in records)
    summary = {
        "source": source.name,
        "total": len(records),
        "unique_items": len({row["item"] for row in records}),
        "categories": dict(sorted(counters.items())),
        "items": sorted(
            ({"category": row["category"], "item": row["item"]} for row in records),
            key=lambda item: (item["category"], item["item"]),
        ),
    }

    output.mkdir(parents=True, exist_ok=True)
    (output / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    rows = [
        "# Отчет по каталогу AI Engineering",
        "",
        f"- Всего записей: {summary['total']}",
        f"- Уникальных элементов: {summary['unique_items']}",
        f"- Категорий: {len(counters)}",
        "",
        "## Записи по категориям",
        "",
    ]
    rows += [
        f"- **{category}**: {count}" for category, count in sorted(counters.items())
    ]
    rows += ["", "## Полный каталог", ""]
    rows += [f"- {row['category']}: {row['item']}" for row in summary["items"]]
    (output / "report.md").write_text("\n".join(rows) + "\n", encoding="utf-8")

    manifest = {
        "project": "ai-engineering-catalog-analyzer",
        "files": ["summary.json", "report.md"],
        "record_count": len(records),
    }
    (output / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Анализ каталога AI Engineering из CSV"
    )
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    summary = make_report(args.input, args.output)
    print(f"Обработано записей: {summary['total']}")
    print(
        f"Категорий: {len(summary['categories'])}; уникальных элементов: {summary['unique_items']}"
    )


if __name__ == "__main__":
    main()
