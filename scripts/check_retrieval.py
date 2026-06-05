import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.retriever import Retriever


def main() -> None:
    retriever = Retriever()

    queries = [
        "NASA space shuttle mission",
        "Lyme disease medical care doctor diagnosis",
        "computer graphics image rendering",
        "car engine problem",
    ]

    for query in queries:
        print("=" * 80)
        print("QUERY:", query)
        results = retriever.search(query, k=3)

        for hit in results:
            print(f"doc_id={hit['doc_id']} score={hit['score']:.4f} name={hit['name']}")
            print(hit["text"][:300].replace("\n", " "))
            print()


if __name__ == "__main__":
    main()
