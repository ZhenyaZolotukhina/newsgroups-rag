import json
import pickle
from pathlib import Path

import pytest
import scipy.sparse
from sklearn.feature_extraction.text import TfidfVectorizer

from app.retriever import Retriever


@pytest.fixture
def mini_index(tmp_path: Path):
    chunks = [
        {
            "chunk_id": "1_0",
            "doc_id": "1",
            "name": "Space post",
            "text": "NASA space shuttle mission orbit planet astronomy.",
        },
        {
            "chunk_id": "2_0",
            "doc_id": "2",
            "name": "Medical post",
            "text": "Medical treatment disease symptoms doctor hospital.",
        },
        {
            "chunk_id": "3_0",
            "doc_id": "3",
            "name": "Graphics post",
            "text": "Computer graphics image rendering ray tracing.",
        },
    ]

    chunks_path = tmp_path / "chunks.jsonl"

    with chunks_path.open("w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(chunk) + "\n")

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform([chunk["text"] for chunk in chunks])

    vectorizer_path = tmp_path / "vectorizer.pkl"
    matrix_path = tmp_path / "matrix.npz"

    with vectorizer_path.open("wb") as f:
        pickle.dump(vectorizer, f)

    scipy.sparse.save_npz(matrix_path, matrix)

    return {
        "vectorizer_path": vectorizer_path,
        "matrix_path": matrix_path,
        "chunks_path": chunks_path,
    }


def test_search_returns_results(mini_index):
    retriever = Retriever(**mini_index)
    results = retriever.search("NASA mission", k=1)
    assert len(results) == 1


def test_search_result_has_required_fields(mini_index):
    retriever = Retriever(**mini_index)
    result = retriever.search("medical disease", k=1)[0]

    assert "doc_id" in result
    assert "score" in result
    assert "text" in result
    assert "name" in result


def test_search_prefers_space_document(mini_index):
    retriever = Retriever(**mini_index)
    result = retriever.search("NASA orbit planet", k=1)[0]

    assert result["doc_id"] == "1"
    assert result["score"] > 0


def test_search_prefers_graphics_document(mini_index):
    retriever = Retriever(**mini_index)
    result = retriever.search("graphics rendering image", k=1)[0]

    assert result["doc_id"] == "3"
    assert result["score"] > 0
