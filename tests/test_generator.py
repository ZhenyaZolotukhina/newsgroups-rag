from app.generator import ask, build_answer, is_out_of_scope_question
from app.prompts import REFUSAL_NO_CONTEXT, REFUSAL_OUT_OF_SCOPE


def test_generator_refuses_without_relevant_context():
    hits = [
        {
            "doc_id": "1",
            "name": "Unrelated",
            "text": "Unrelated text",
            "score": 0.0,
        }
    ]

    assert build_answer(hits) == REFUSAL_NO_CONTEXT


def test_generator_includes_sources_in_answer():
    hits = [
        {
            "doc_id": "42",
            "name": "Space post",
            "text": "NASA space shuttle mission.",
            "score": 0.5,
        }
    ]

    answer = build_answer(hits)

    assert "doc_id=42" in answer
    assert "Space post" in answer


def test_out_of_scope_recipe_question_detected():
    question = "What are the best ingredients for a chocolate cake recipe?"
    assert is_out_of_scope_question(question) is True


def test_out_of_scope_question_returns_no_sources():
    result = ask("What are the best ingredients for a chocolate cake recipe?")

    assert result["answer"] == REFUSAL_OUT_OF_SCOPE
    assert result["sources"] == []
