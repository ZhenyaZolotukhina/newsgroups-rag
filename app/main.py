"""Streamlit UI."""

import streamlit as st

from app.config import INDEX_CHUNKS_JSONL, MATRIX_NPZ, TOP_K, VECTORIZER_PKL, MIN_SCORE
from app.generator import ask
from app.retriever import Retriever


DEMO_QUESTIONS = [
    "What do people discuss about space missions and NASA?",
    "What do posts say about Lyme disease and medical care?",
    "What do people say about computer graphics and rendering?",
    "What are the best ingredients for a chocolate cake recipe?",
]


def index_exists() -> bool:
    return all(path.exists() for path in [VECTORIZER_PKL, MATRIX_NPZ, INDEX_CHUNKS_JSONL])


@st.cache_resource
def load_retriever() -> Retriever:
    return Retriever()


def render_source(i: int, source: dict, expanded: bool = True) -> None:
    label = f"[{i}] doc_id={source['doc_id']} · score={source['score']:.4f}"

    with st.expander(label, expanded=expanded):
        st.markdown(f"**{source['name']}**")
        st.caption(f"source_file: {source.get('source_file', '')}")
        st.text(source["text"])


def main() -> None:
    st.set_page_config(page_title="20 Newsgroups RAG", layout="wide")

    st.title("20 Newsgroups Educational RAG")
    st.caption("Учебный RAG: 20 Newsgroups dataset + TF-IDF + источники")

    if not index_exists():
        st.error(
            "Индекс не собран.\n\n"
            "Сначала выполните:\n\n"
            "`uv run python scripts/build_index.py`"
        )
        st.stop()

    st.sidebar.header("Demo-вопросы")

    for question in DEMO_QUESTIONS:
        if st.sidebar.button(question, use_container_width=True):
            st.session_state["question"] = question

    question = st.text_input("Ваш вопрос", key="question")

    if st.button("Спросить", type="primary"):
        if not question.strip():
            st.warning("Введите вопрос.")
            st.stop()

        with st.spinner("Ищем релевантные фрагменты..."):
            result = ask(question, k=TOP_K, retriever=load_retriever())

        st.subheader("Ответ")
        st.text(result["answer"])

        if result["sources"]:
            st.subheader("Найденные фрагменты top-k")

            for i, source in enumerate(result["sources"], 1):
                render_source(i, source, expanded=source["score"] >= MIN_SCORE)

            st.subheader("Источники")

            for source in result["sources"]:
                st.write(
                    {
                        "doc_id": source["doc_id"],
                        "score": round(source["score"], 4),
                        "name": source["name"],
                    }
                )
        else:
            st.info("Источники не показаны, потому что вопрос был отклонён как вне области проекта.")


if __name__ == "__main__":
    main()
