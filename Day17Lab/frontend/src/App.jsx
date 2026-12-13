
import { useState } from "react";
import "./App.css";

function App() {
  const [query, setQuery] = useState("");
  const [suggestions, setSuggestions] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function findSimilarTickets(event) {
    event.preventDefault();

    if (query.trim().length < 3) {
      setError("Please enter at least 3 characters.");
      return;
    }

    setLoading(true);
    setError("");
    setSuggestions([]);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/tickets/similar",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({ query })
        }
      );

      if (!response.ok) {
        throw new Error("Unable to retrieve similar tickets.");
      }

      const data = await response.json();
      setSuggestions(data.suggestions);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">
      <header>
        <h1>Similar Resolved Tickets</h1>
        <p>
          Find previously resolved support tickets
          using AI-powered semantic search.
        </p>
      </header>

      <main>
        <form onSubmit={findSimilarTickets}>
          <label htmlFor="ticket-query">
            Describe your ticket
          </label>

          <textarea
            id="ticket-query"
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            placeholder="Example: My laptop is not powering on..."
            rows="4"
          />

          <button type="submit" disabled={loading}>
            {loading ? "Searching..." : "Find Similar Tickets"}
          </button>
        </form>

        {error && <p className="error">{error}</p>}

        {suggestions.length > 0 && (
          <section className="results">
            <h2>Top {suggestions.length} Similar Tickets</h2>

            {suggestions.map((ticket, index) => (
              <article className="ticket-card" key={ticket.ticket_id}>
                <div className="ticket-heading">
                  <h3>
                    {index + 1}. {ticket.title}
                  </h3>

                  <span className="score">
                    {(ticket.similarity_score * 100).toFixed(2)}%
                    similarity
                  </span>
                </div>

                <p>
                  <strong>Ticket ID:</strong> {ticket.ticket_id}
                </p>

                <p>
                  <strong>Category:</strong> {ticket.category}
                </p>

                <p>
                  <strong>Status:</strong> {ticket.status}
                </p>

                <p>
                  <strong>Resolution:</strong> {ticket.resolution}
                </p>
              </article>
            ))}
          </section>
        )}
      </main>
    </div>
  );
}

export default App;
