"""Rules and refusal messages for demo answer."""

REFUSAL_NO_CONTEXT = (
    "В базе не найдено релевантных фрагментов. "
    "Ответить по данным невозможно."
)

REFUSAL_EMPTY_QUESTION = "Задайте вопрос."

REFUSAL_OUT_OF_SCOPE = (
    "Этот вопрос вне области проекта. "
    "RAG индексирует тексты 20 Newsgroups по темам space, medicine, graphics, autos, hockey, politics, religion и cryptography. "
    "Поэтому я не буду отвечать на вопрос без подходящих источников."
)
