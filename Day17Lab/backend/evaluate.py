
import csv
from pathlib import Path

from backend.embeddings import generate_embeddings
from backend.vector_store import collection

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_PATH = BASE_DIR / "evaluation" / "evaluation.csv"

QUERIES = [
    "My laptop will not turn on.",
    "My computer takes too long to boot and applications are slow.",
    "My wireless internet connection keeps dropping.",
    "I cannot connect to the company VPN from home.",
    "Windows crashes with a blue screen during startup.",
    "Some keys on my laptop keyboard do not work.",
    "My computer cannot find the office network printer.",
    "Outlook crashes whenever I open an email.",
    "My laptop gets very hot and shuts down.",
    "I get access denied when opening a shared network folder."
]


def main():
    # One batch API request for all 10 query embeddings.
    embeddings = generate_embeddings(
        QUERIES,
        "RETRIEVAL_QUERY"
    )

    rows = []

    for query, embedding in zip(QUERIES, embeddings):
        results = collection.query(
            query_embeddings=[embedding],
            n_results=3
        )

        for rank, (metadata, distance) in enumerate(
            zip(
                results["metadatas"][0],
                results["distances"][0]
            ),
            start=1
        ):
            rows.append({
                "query": query,
                "rank": rank,
                "ticket_id": metadata["ticket_id"],
                "title": metadata["title"],
                "similarity_score": round(1 - distance, 4),
                "relevance": "",
                "comments": ""
            })

    with open(
        OUTPUT_PATH,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "query",
                "rank",
                "ticket_id",
                "title",
                "similarity_score",
                "relevance",
                "comments"
            ]
        )

        writer.writeheader()
        writer.writerows(rows)

    print("Evaluation completed.")
    print("Queries evaluated:", len(QUERIES))
    print("Total retrieved suggestions:", len(rows))
    print("Evaluation file:", OUTPUT_PATH)


if __name__ == "__main__":
    main()
