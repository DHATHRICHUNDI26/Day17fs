# Day17Lab – Similar Resolved Ticket Suggestions

## 1. Objective

Implement a feature that suggests similar previously resolved support tickets when a user searches or describes a current ticket.

The system will use text embeddings and vector similarity search to retrieve the three most relevant resolved tickets.

## 2. Functional Requirements

1. Generate embeddings for resolved tickets using the Gemini Embedding API.
2. Store ticket embeddings in ChromaDB.
3. Accept a new ticket description through a FastAPI endpoint.
4. Generate an embedding for the incoming query.
5. Search the vector database for similar resolved tickets.
6. Return the top 3 matching tickets.
7. Include a similarity score with each suggestion.
8. Display suggestions and scores in the React frontend.

## 3. Evaluation Requirements

- Prepare 10 test queries.
- Retrieve the top 3 suggestions for each query.
- Manually judge relevance.
- Record relevant and irrelevant suggestions.
- Calculate retrieval relevance results.

## 4. Performance Requirements

- Profile the similarity-search endpoint.
- Measure response latency locally.
- Record average latency and p95 latency.
- Target: p95 latency below 1.5 seconds.

## 5. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.11 |
| Embedding API | Gemini Embedding API |
| Vector database | ChromaDB |
| Backend | FastAPI |
| Frontend | React |
| Testing | pytest |

## 6. Expected Deliverables

- Working similarity-search feature.
- FastAPI endpoint.
- React interface showing top 3 suggestions and scores.
- 10-query manual evaluation sheet.
- Endpoint latency measurement.
- Pull request.
- Working demonstration.

## 7. Scope

Only implement the similar resolved ticket suggestion feature. Avoid unrelated functionality.