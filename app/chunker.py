"""Chunking: documents.jsonl -> chunks.jsonl."""

import json
from pathlib import Path

from app.config import CHUNK_MAX_CHARS, CHUNK_OVERLAP, CHUNKS_JSONL, DOCUMENTS_JSONL


def split_paragraphs(text: str) -> list[str]:
    return [p.strip() for p in text.split("\n\n") if p.strip()]


def split_long_text(text: str, max_chars: int) -> list[str]:
    if len(text) <= max_chars:
        return [text]

    parts = []
    start = 0

    while start < len(text):
        end = min(start + max_chars, len(text))
        parts.append(text[start:end])
        start = end

    return parts


def chunk_text(
    text: str,
    max_chars: int = CHUNK_MAX_CHARS,
    overlap: int = CHUNK_OVERLAP,
) -> list[str]:
    if not text.strip():
        return []

    raw_chunks = []
    current = ""

    for paragraph in split_paragraphs(text):
        pieces = split_long_text(paragraph, max_chars)

        for piece in pieces:
            candidate = piece if not current else current + "\n\n" + piece

            if len(candidate) <= max_chars:
                current = candidate
            else:
                if current:
                    raw_chunks.append(current)
                current = piece

    if current:
        raw_chunks.append(current)

    if overlap <= 0 or len(raw_chunks) <= 1:
        return raw_chunks

    chunks = [raw_chunks[0]]

    for i in range(1, len(raw_chunks)):
        prefix = raw_chunks[i - 1][-overlap:]
        combined = prefix + raw_chunks[i]
        chunks.append(combined[:max_chars])

    return chunks


def chunk_document(doc: dict) -> list[dict]:
    result = []

    for i, text in enumerate(chunk_text(doc["text"])):
        result.append(
            {
                "chunk_id": f"{doc['doc_id']}_{i}",
                "doc_id": doc["doc_id"],
                "name": doc["name"],
                "text": text,
                "source_file": doc.get("source_file", ""),
            }
        )

    return result


def load_jsonl(path: Path) -> list[dict]:
    items = []

    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                items.append(json.loads(line))

    return items


def write_jsonl(items: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as f:
        for item in items:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")


def run(input_path: Path = DOCUMENTS_JSONL, output_path: Path = CHUNKS_JSONL) -> int:
    if not input_path.exists():
        raise FileNotFoundError(f"Не найден файл: {input_path}")

    documents = load_jsonl(input_path)
    chunks = []

    for doc in documents:
        chunks.extend(chunk_document(doc))

    write_jsonl(chunks, output_path)
    return len(chunks)


def main() -> None:
    count = run()
    print(f"Записано {count} чанков -> {CHUNKS_JSONL}")


if __name__ == "__main__":
    main()
