from backend.vector_store import index_resolved_tickets

if __name__ == "__main__":
    count = index_resolved_tickets()
    print(f"Successfully indexed {count} resolved tickets.")