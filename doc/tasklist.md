# Tasklist

| Итерация | Название | Проверка | Статус |
|---|---|---|---|
| 0 | Scaffold | `uv run python -c "import app.config"` | ✅ |
| 1 | Demo data | проверить 1000+ записей в `datasets.json` | ✅ |
| 2 | Ingestion | `uv run python scripts/ingest.py` | ✅ |
| 3 | Chunking | `uv run pytest tests/test_chunking.py -v` | ✅ |
| 4 | Index | `uv run python scripts/build_index.py` | ✅ |
| 5 | Retrieval | `uv run python scripts/check_retrieval.py` | ✅ |
| 6 | Demo answer | `uv run python scripts/check_generator.py` | ✅ |
| 7 | Streamlit UI | `uv run streamlit run app/main.py` | ✅ |
| 8 | Tests + README | `uv run pytest tests/ -v` | ✅ |
| 9 | Improvements | README + `IMPROVEMENTS.md` | ✅ |

## Критерии завершения MVP

- 1000+ записей в `datasets.json`;
- индекс строится;
- UI работает;
- источники показываются;
- 3 demo-вопроса и 1 negative-вопрос описаны;
- тесты зелёные.
