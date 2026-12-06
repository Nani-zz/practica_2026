# AI Engineering Catalog Analyzer

Небольшой проект для анализа CSV-каталога понятий и элементов AI Engineering. Программа проверяет структуру и заполненность данных, считает записи по категориям и число уникальных элементов, затем создает Markdown-отчет и JSON-сводку.

## Запуск локально

```bash
python -m pip install -r requirements-dev.txt
python -m src.project_demo --input data/sample.csv --output dist
```

Результаты появятся в `dist/report.md`, `dist/summary.json` и `dist/manifest.json`.

## Проверки

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest -q
python scripts/quality_gate.py
```

Quality CI запускается при push в `master` и вручную. Он проверяет линтинг, форматирование, тесты, гигиену репозитория и декларацию моделей; диагностические результаты сохраняются в `reports/quality.json`.

Project CI запускается вручную: выполняет анализ `data/sample.csv`, публикует созданные файлы как артефакт и во втором job проверяет полученный манифест.

## Что сделано в рамках задания

Реализованы проверка CSV, агрегирование по категориям, подсчет уникальных элементов, генерация Markdown/JSON и тесты на корректные и ошибочные данные. Исправлен подсчет слов для произвольных пробелов, табуляций и переводов строк.
