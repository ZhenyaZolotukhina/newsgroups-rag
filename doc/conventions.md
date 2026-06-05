# Conventions

## Границы изменений

Делаем простой учебный MVP. Не добавляем лишние фреймворки и сложную архитектуру.

## Архитектура модулей

- `scripts/prepare_datasets.py` — подготовка данных;

- `scripts/ingest.py` — JSON → documents;

- `app/chunker.py` — нарезка;

- `scripts/build_index.py` — индекс;

- `app/retriever.py` — поиск;

- `app/generator.py` — demo-ответ;

- `app/main.py` — Streamlit UI.

## Правила ответа

Ответ строится только по найденным фрагментам. Если релевантного контекста нет, система должна явно отказаться.

## Тестовые требования

Минимум 6 тестов:

- chunking;

- ingestion;

- retrieval;

- generator refusal;

- sources contain `doc_id`;

- свой дополнительный тест на порог релевантности.

## Правила по данным

В репозиторий коммитится `data/raw/datasets.json`. Сырые CSV, индекс и processed-файлы не коммитятся.
