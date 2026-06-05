from app.chunker import chunk_text


def test_chunk_text_returns_chunks():
    text = "Paragraph one.\n\nParagraph two."
    chunks = chunk_text(text, max_chars=100, overlap=0)
    assert chunks
    assert all(isinstance(chunk, str) for chunk in chunks)


def test_chunk_text_respects_max_chars():
    text = "a" * 1000
    chunks = chunk_text(text, max_chars=200, overlap=0)
    assert len(chunks) == 5
    assert all(len(chunk) <= 200 for chunk in chunks)


def test_empty_text_returns_empty_list():
    assert chunk_text("   ") == []
