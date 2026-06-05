"""Prepare data/raw/datasets.json from the 20 Newsgroups dataset.

This dataset is downloaded via scikit-learn and converted into the format
expected by our educational RAG pipeline.
"""

import json
import sys
from pathlib import Path

from sklearn.datasets import fetch_20newsgroups

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.config import RAW_DATASETS


CATEGORIES = [
    "sci.space",
    "sci.med",
    "comp.graphics",
    "rec.autos",
    "rec.sport.hockey",
    "talk.politics.misc",
    "talk.religion.misc",
    "sci.crypt",
]


def clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [line.strip() for line in text.split("\n")]
    lines = [line for line in lines if line]

    return "\n".join(lines).strip()


def main() -> None:
    RAW_DATASETS.parent.mkdir(parents=True, exist_ok=True)

    dataset = fetch_20newsgroups(
        subset="all",
        categories=CATEGORIES,
        remove=("headers", "footers", "quotes"),
        shuffle=True,
        random_state=42,
    )

    records = []

    for i, text in enumerate(dataset.data):
        cleaned = clean_text(text)

        if len(cleaned) < 120:
            continue

        category = dataset.target_names[dataset.target[i]]

        records.append(
            {
                "id": f"20ng_{i}",
                "name": f"20 Newsgroups — {category}",
                "category": category,
                "text": (
                    f"Category: {category}\n\n"
                    f"Newsgroup post:\n"
                    f"{cleaned}"
                ),
            }
        )

    records = records[:3000]

    if len(records) < 1000:
        raise RuntimeError(f"Expected at least 1000 records, got {len(records)}")

    payload = {
        "source": "20 Newsgroups dataset via scikit-learn",
        "description": (
            "Public text dataset with posts from 20 newsgroups. "
            "This project uses selected categories for an educational RAG pipeline."
        ),
        "categories": CATEGORIES,
        "datasets": records,
    }

    RAW_DATASETS.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"Saved {len(records)} records -> {RAW_DATASETS}")


if __name__ == "__main__":
    main()
