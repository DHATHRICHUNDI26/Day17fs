# Day17Lab – Implementation Plan

## Phase 1: Project Setup
- Initialize project directory.
- Create Python virtual environment.
- Install required backend dependencies.
- Configure Gemini API credentials.
- Create backend and frontend folders.

## Phase 2: Resolved Ticket Embeddings
- Prepare resolved ticket sample data.
- Generate embeddings using Gemini.
- Store embeddings and ticket metadata in ChromaDB.
- Verify stored records.

## Phase 3: FastAPI Similarity Search
- Create FastAPI application.
- Implement ticket similarity-search endpoint.
- Generate embeddings for incoming queries.
- Retrieve the top 3 similar resolved tickets.
- Return ticket details and similarity scores.

## Phase 4: React Frontend
- Create ticket description input.
- Connect React to the FastAPI endpoint.
- Display the top 3 suggestions.
- Display similarity scores.

## Phase 5: Testing and Evaluation
- Write pytest tests.
- Prepare 10 evaluation queries.
- Manually judge retrieval relevance.
- Record evaluation results.

## Phase 6: Performance Profiling
- Profile the similarity-search endpoint.
- Execute multiple requests locally.
- Calculate average and p95 latency.
- Verify the p95 target of less than 1.5 seconds.

## Phase 7: Final Demonstration
- Run backend and frontend.
- Demonstrate similar ticket suggestions.
- Capture evaluation and performance evidence.
- Prepare changes for a pull request.

## Completion Criteria

- [ ] Resolved tickets successfully embedded.
- [ ] Embeddings stored in ChromaDB.
- [ ] Similarity endpoint working.
- [ ] Top 3 suggestions returned.
- [ ] Similarity scores displayed in React.
- [ ] pytest tests passing.
- [ ] 10-query evaluation completed.
- [ ] p95 latency below 1.5 seconds.
- [ ] Demo completed.
- [ ] PR prepared.