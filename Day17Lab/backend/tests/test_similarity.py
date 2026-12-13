from fastapi.testclient import TestClient

import backend.main as main

client = TestClient(main.app)


def mock_search(query, top_k=3):
    return [
        {
            "ticket_id": 1001,
            "title": "Laptop not starting",
            "category": "Hardware",
            "status": "Resolved",
            "resolution": "Power reset performed.",
            "similarity_score": 0.7236
        },
        {
            "ticket_id": 1002,
            "title": "Laptop running slowly",
            "category": "Performance",
            "status": "Resolved",
            "resolution": "RAM upgraded.",
            "similarity_score": 0.6101
        },
        {
            "ticket_id": 1006,
            "title": "Keyboard keys not responding",
            "category": "Hardware",
            "status": "Resolved",
            "resolution": "Keyboard replaced.",
            "similarity_score": 0.6061
        }
    ][:top_k]


def test_similarity_search_returns_three_results(monkeypatch):
    monkeypatch.setattr(
        main,
        "search_similar_tickets",
        mock_search
    )

    response = client.post(
        "/tickets/similar",
        json={"query": "Laptop not powering on"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_suggestions"] == 3
    assert len(data["suggestions"]) == 3
    assert data["suggestions"][0]["ticket_id"] == 1001


def test_similarity_scores_are_returned(monkeypatch):
    monkeypatch.setattr(
        main,
        "search_similar_tickets",
        mock_search
    )

    response = client.post(
        "/tickets/similar",
        json={"query": "Laptop issue"}
    )

    suggestions = response.json()["suggestions"]

    for ticket in suggestions:
        assert "similarity_score" in ticket
        assert 0 <= ticket["similarity_score"] <= 1


def test_empty_query_is_rejected():
    response = client.post(
        "/tickets/similar",
        json={"query": ""}
    )

    assert response.status_code == 422


def test_short_query_is_rejected():
    response = client.post(
        "/tickets/similar",
        json={"query": "ab"}
    )

    assert response.status_code == 422