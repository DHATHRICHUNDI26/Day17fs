import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv(
    "GEMINI_EMBEDDING_MODEL",
    "gemini-embedding-001"
)

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=API_KEY)


def generate_embeddings(texts: list[str], task_type: str) -> list[list[float]]:
    response = client.models.embed_content(
        model=MODEL,
        contents=texts,
        config=types.EmbedContentConfig(
            task_type=task_type,
            output_dimensionality=768
        )
    )

    return [
        embedding.values
        for embedding in response.embeddings
    ]


def embed_documents(texts: list[str]) -> list[list[float]]:
    return generate_embeddings(texts, "RETRIEVAL_DOCUMENT")


def embed_query(text: str) -> list[float]:
    return generate_embeddings(
        [text],
        "RETRIEVAL_QUERY"
    )[0]