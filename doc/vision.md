# Vision

## Название проекта

20 Newsgroups Educational RAG

## Технологии

| Слой | Выбор |
|---|---|
| Язык | Python 3.10+ |
| Окружение | uv |
| UI | Streamlit |
| Retrieval | TF-IDF + cosine similarity |
| Индекс | локальные файлы в `data/index/` |
| Тесты | pytest |
| Данные | 20 Newsgroups dataset |

## Как строится pipeline

1. `scripts/prepare_datasets.py` готовит `data/raw/datasets.json`.
2. `scripts/ingest.py` превращает `datasets.json` в `documents.jsonl`.
3. `app/chunker.py` нарезает документы на чанки.
4. `scripts/build_index.py` строит TF-IDF матрицу.
5. `app/retriever.py` ищет top-k релевантных фрагментов.
6. `app/generator.py` формирует demo-ответ.
7. `app/main.py` показывает Streamlit UI.

## Как работает поиск

Вопрос пользователя превращается в TF-IDF вектор. Затем считается cosine similarity между вопросом и чанками. Возвращаются top-k фрагментов с:

- `doc_id`;
- `score`;
- `name`;
- текстом источника.

## Что не используем в MVP

- внешнюю LLM;
- OpenAI API;
- LangChain;
- ChromaDB/Qdrant;
- Docker.

## Почему так

Цель домашнего задания — показать понимание каждого этапа RAG pipeline. Поэтому выбран простой и прозрачный pipeline без скрытой магии.