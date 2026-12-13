import json
from pathlib import Path

import chromadb

from backend.embeddings import embed_documents, embed_query

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "resolved_tickets.json"
DB_PATH = BASE_DIR / "chroma_db"

client = chromadb.PersistentClient(path=str(DB_PATH))

collection = client.get_or_create_collection(
    name="resolved_tickets",
    metadata={"hnsw:space": "cosine"}
)


def build_ticket_text(ticket: dict) -> str:
    return (
        f"Title: {ticket['title']}\n"
        f"Description: {ticket['description']}\n"
        f"Resolution: {ticket['resolution']}"
    )


def index_resolved_tickets():
    tickets = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    tickets = [
        ticket for ticket in tickets
        if ticket["status"].lower() == "resolved"
    ]

    texts = [build_ticket_text(ticket) for ticket in tickets]

    embeddings = embed_documents(texts)

    collection.upsert(
        ids=[str(ticket["ticket_id"]) for ticket in tickets],
        embeddings=embeddings,
        documents=texts,
        metadatas=[
            {
                "ticket_id": ticket["ticket_id"],
                "title": ticket["title"],
                "category": ticket["category"],
                "resolution": ticket["resolution"],
                "status": ticket["status"]
            }
            for ticket in tickets
        ]
    )

    return len(tickets)


def search_similar_tickets(query: str, top_k: int = 3):
    query_embedding = embed_query(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count())
    )

    suggestions = []

    if not results["ids"]:
        return suggestions

    for metadata, distance in zip(
        results["metadatas"][0],
        results["distances"][0]
    ):
        suggestions.append({
            **metadata,
            "similarity_score": round(
                max(0.0, 1.0 - distance), 4
            )
        })

    return suggestions