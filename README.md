# 20 Newsgroups Educational RAG

Учебный RAG-проект по текстам **20 Newsgroups dataset**.

Проект показывает полный pipeline:

```text
ingest → chunking → index → retrieval → demo-answer → UI
```

RAG работает локально: без внешней LLM, без API-ключей и без внешней векторной базы. Для поиска используется TF-IDF и cosine similarity.

---

## Что сделано

- подготовка датасета в формате `data/raw/datasets.json`;
- ingestion из `datasets.json` в `documents.jsonl`;
- chunking документов;
- построение TF-IDF индекса;
- retrieval top-k релевантных фрагментов;
- demo-answer на основе найденных источников;
- refusal logic для вопросов вне области проекта;
- Streamlit UI;
- вывод источников в UI: `doc_id`, `score`, текст чанка;
- тесты для chunking, retrieval и generator;
- описание данных в `doc/DATA.md`;
- описание улучшений в `IMPROVEMENTS.md`.

---

## Данные

Источник данных: **20 Newsgroups dataset** через `sklearn.datasets.fetch_20newsgroups`.

В проекте используется **3000 текстовых записей** из выбранных категорий:

- `sci.space`
- `sci.med`
- `comp.graphics`
- `rec.autos`
- `rec.sport.hockey`
- `talk.politics.misc`
- `talk.religion.misc`
- `sci.crypt`

Файл с подготовленными данными:

```text
data/raw/datasets.json
```

Описание данных:

```text
doc/DATA.md
```

Индексируется поле `text`, в котором хранится категория и текст сообщения из newsgroup.

---

## Структура проекта

```text
app/
  __init__.py
  config.py
  chunker.py
  retriever.py
  generator.py
  prompts.py
  main.py

scripts/
  prepare_datasets.py
  ingest.py
  build_index.py
  check_retrieval.py
  check_generator.py

data/
  raw/
    datasets.json
  processed/
  index/

doc/
  00_project_idea.md
  vision.md
  conventions.md
  tasklist.md
  workflow.md
  DATA.md

tests/
  test_chunking.py
  test_retrieval.py
  test_generator.py

screenshots/
  demo_space.png
  demo_medical.png
  demo_graphics.png
  demo_negative.png

IMPROVEMENTS.md
README.md
pyproject.toml
uv.lock
```

---

## Требования

- Python 3.10+
- uv

Проверить Python:

```bash
python3 --version
```

Проверить uv:

```bash
uv --version
```

---

## Установка

Из корня проекта:

```bash
uv sync
```

---

## Подготовка данных

Если файла `data/raw/datasets.json` ещё нет, его можно создать командой:

```bash
uv run python scripts/prepare_datasets.py
```

Проверить количество записей:

```bash
uv run python -c "import json; d=json.load(open('data/raw/datasets.json')); print(len(d['datasets']))"
```

Ожидаемый результат:

```text
3000
```

---

## Сборка индекса

Основная команда:

```bash
uv run python scripts/build_index.py
```

Команда выполняет этапы:

```text
datasets.json → documents.jsonl → chunks.jsonl → TF-IDF index
```

После выполнения создаются артефакты:

```text
data/index/vectorizer.pkl
data/index/matrix.npz
data/index/chunks.jsonl
```

Эти файлы не коммитятся, потому что они пересобираются локально.

---

## Запуск UI

Основная команда из условия:

```bash
uv run streamlit run app/main.py
```

Если в локальной среде executable `streamlit` не находится, можно запустить через Python-модуль:

```bash
uv run python -m streamlit run app/main.py
```

После запуска открыть в браузере:

```text
http://localhost:8501
```

---

## Demo-вопросы

| Тип | Вопрос | Ожидаемое поведение |
|---|---|---|
| Demo 1 | `What do people discuss about space missions and NASA?` | Ответ с источниками |
| Demo 2 | `What do posts say about Lyme disease and medical care?` | Ответ с источниками |
| Demo 3 | `What do people say about computer graphics and rendering?` | Ответ с источниками |
| Negative | `What are the best ingredients for a chocolate cake recipe?` | Отказ без выдумок |

---

## Проверка retrieval

```bash
uv run python scripts/check_retrieval.py
```

Скрипт выводит найденные фрагменты с:

- `doc_id`;
- `score`;
- названием источника;
- текстом фрагмента.

---

## Проверка demo-answer

```bash
uv run python scripts/check_generator.py
```

Для negative-вопроса ожидается отказ:

```text
QUESTION: What are the best ingredients for a chocolate cake recipe?
Этот вопрос вне области проекта. RAG индексирует тексты 20 Newsgroups по темам space, medicine, graphics, autos, hockey, politics, religion и cryptography. Поэтому я не буду отвечать на вопрос без подходящих источников.
SOURCES: 0
```

---

## Тесты

Основная рабочая команда:

```bash
uv run python -m pytest tests/ -v
```

Ожидаемый результат:

```text
11 passed
```

Если в окружении доступен прямой executable `pytest`, можно также использовать:

```bash
uv run pytest tests/ -v
```

---

## Скриншоты UI

### Demo 1: space / NASA

![Space demo](screenshots/demo_space.png)

### Demo 2: medicine / Lyme disease

![Medical demo](screenshots/demo_medical.png)

### Demo 3: computer graphics

![Graphics demo](screenshots/demo_graphics.png)

### Negative question

![Negative demo](screenshots/demo_negative.png)

---

## Реализованные улучшения

Подробное описание находится в:

```text
IMPROVEMENTS.md
```

Реализовано:

1. **Диагностический Streamlit UI**

   UI показывает найденные источники: `doc_id`, score, название источника и текст чанка.

2. **Out-of-scope refusal logic**

   Для явно неподходящих вопросов система отказывается отвечать и не показывает случайные источники.

---

## Ограничения

- используется TF-IDF, а не embeddings;
- внешняя LLM не подключается;
- ответы строятся только на основе найденных фрагментов;
- если релевантного контекста нет или вопрос вне области проекта, система отказывается отвечать;
- проект является учебным MVP.
