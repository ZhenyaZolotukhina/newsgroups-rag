"""Demo answer from retrieved chunks."""

from app.config import MIN_SCORE, TOP_K
from app.prompts import (
    REFUSAL_EMPTY_QUESTION,
    REFUSAL_NO_CONTEXT,
    REFUSAL_OUT_OF_SCOPE,
)
from app.retriever import Retriever


OUT_OF_SCOPE_KEYWORDS = {
    "recipe",
    "recipes",
    "cook",
    "cooking",
    "bake",
    "baking",
    "cake",
    "chocolate cake",
    "ingredients",
    "dish",
    "dinner",
    "breakfast",
    "lunch",
    "restaurant",
    "meal",
}

PROJECT_SCOPE_KEYWORDS = {
    "space",
    "nasa",
    "mission",
    "shuttle",
    "orbit",
    "planet",
    "medical",
    "medicine",
    "disease",
    "doctor",
    "symptoms",
    "treatment",
    "graphics",
    "image",
    "rendering",
    "computer graphics",
    "car",
    "auto",
    "engine",
    "hockey",
    "politics",
    "religion",
    "cryptography",
    "encryption",
    "crypto",
}


def is_out_of_scope_question(question: str) -> bool:
    """Return True for clearly unsupported user intents.

    This is a simple educational guardrail. TF-IDF can retrieve texts that
    share words with the question even when the question is not actually
    within the intended scope of the project.
    """
    normalized = question.lower()

    has_denied_intent = any(keyword in normalized for keyword in OUT_OF_SCOPE_KEYWORDS)
    has_project_intent = any(keyword in normalized for keyword in PROJECT_SCOPE_KEYWORDS)

    return has_denied_intent and not has_project_intent


def relevant_hits(hits: list[dict]) -> list[dict]:
    return [hit for hit in hits if hit["score"] >= MIN_SCORE]


def build_answer(hits: list[dict]) -> str:
    relevant = relevant_hits(hits)

    if not relevant:
        return REFUSAL_NO_CONTEXT

    lines = ["На основании найденных фрагментов можно сказать следующее:"]

    for i, hit in enumerate(relevant, 1):
        short_text = hit["text"][:900].strip()
        lines.append("")
        lines.append(f"[{i}] {hit['name']}")
        lines.append(f"Источник: doc_id={hit['doc_id']}, score={hit['score']:.3f}")
        lines.append(short_text)

    return "\n".join(lines)


def format_sources(hits: list[dict]) -> list[dict]:
    return [
        {
            "doc_id": hit["doc_id"],
            "name": hit.get("name", ""),
            "text": hit["text"],
            "score": hit["score"],
            "source_file": hit.get("source_file", ""),
        }
        for hit in hits
    ]


def ask(question: str, k: int = TOP_K, retriever: Retriever | None = None) -> dict:
    if not question.strip():
        return {"answer": REFUSAL_EMPTY_QUESTION, "sources": []}

    if is_out_of_scope_question(question):
        return {"answer": REFUSAL_OUT_OF_SCOPE, "sources": []}

    r = retriever or Retriever()
    hits = r.search(question.strip(), k=k)

    return {
        "answer": build_answer(hits),
        "sources": format_sources(hits),
    }
