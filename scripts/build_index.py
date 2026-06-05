"""Build TF-IDF index."""

import pickle
import shutil
import sys
from pathlib import Path

import scipy.sparse
from sklearn.feature_extraction.text import TfidfVectorizer

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from app.chunker import load_jsonl, run as chunk_run
from app.config import (
    CHUNKS_JSONL,
    DATA_INDEX,
    INDEX_CHUNKS_JSONL,
    MATRIX_NPZ,
    VECTORIZER_PKL,
)
from ingest import run as ingest_run


def build_tfidf(texts: list[str]):
    vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2),
        min_df=2,
        max_df=0.9,
    )
    matrix = vectorizer.fit_transform(texts)
    return vectorizer, matrix


def save_index(vectorizer, matrix, chunks_path: Path = CHUNKS_JSONL) -> None:
    DATA_INDEX.mkdir(parents=True, exist_ok=True)

    with VECTORIZER_PKL.open("wb") as f:
        pickle.dump(vectorizer, f)

    scipy.sparse.save_npz(MATRIX_NPZ, matrix)
    shutil.copy2(chunks_path, INDEX_CHUNKS_JSONL)


def run() -> int:
    doc_count = ingest_run()
    chunk_count = chunk_run()

    chunks = load_jsonl(CHUNKS_JSONL)
    texts = [chunk["text"] for chunk in chunks]

    if not texts:
        raise ValueError("Нет чанков для индексации")

    vectorizer, matrix = build_tfidf(texts)
    save_index(vectorizer, matrix)

    print(f"Документов: {doc_count}")
    print(f"Чанков: {chunk_count}")
    print(f"Матрица: {matrix.shape}")
    print(f"Индекс сохранён -> {DATA_INDEX}")

    return chunk_count


def main() -> None:
    run()


if __name__ == "__main__":
    main()
