import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.generator import ask


def main() -> None:
    questions = [
        "What do people discuss about space missions and NASA?",
        "What do posts say about Lyme disease and medical care?",
        "What do people say about computer graphics and rendering?",
        "What are the best ingredients for a chocolate cake recipe?",
    ]

    for question in questions:
        print("=" * 80)
        print("QUESTION:", question)
        result = ask(question)
        print(result["answer"])
        print("SOURCES:", len(result["sources"]))


if __name__ == "__main__":
    main()
