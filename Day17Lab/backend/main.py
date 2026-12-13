from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from backend.vector_store import search_similar_tickets

app = FastAPI(title="Similar Resolved Tickets API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SearchRequest(BaseModel):
    query: str = Field(min_length=3, max_length=2000)


@app.get("/")
def home():
    return {"message": "Similar Resolved Tickets API is running"}


@app.post("/tickets/similar")
def similar_tickets(request: SearchRequest):
    try:
        suggestions = search_similar_tickets(
            query=request.query,
            top_k=3
        )

        return {
            "query": request.query,
            "total_suggestions": len(suggestions),
            "suggestions": suggestions
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Similarity search failed. Check backend logs."
        ) from exc
