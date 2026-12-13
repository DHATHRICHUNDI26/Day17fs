
import asyncio
import httpx
import time
import statistics
import json
from pathlib import Path

URL = "http://127.0.0.1:8000/tasks/slow"

TOTAL_REQUESTS = 50
CONCURRENCY = 10


async def main():
    latencies = []
    errors = 0

    limits = httpx.Limits(
        max_connections=CONCURRENCY,
        max_keepalive_connections=CONCURRENCY
    )

    async with httpx.AsyncClient(
        limits=limits,
        timeout=30.0
    ) as client:

        semaphore = asyncio.Semaphore(CONCURRENCY)

        async def send_request():
            nonlocal errors

            async with semaphore:
                start = time.perf_counter()

                try:
                    response = await client.get(URL)
                    response.raise_for_status()

                    elapsed = time.perf_counter() - start
                    latencies.append(elapsed * 1000)

                except Exception as exc:
                    errors += 1
                    print("Request failed:", exc)

        start_time = time.perf_counter()

        await asyncio.gather(
            *[send_request() for _ in range(TOTAL_REQUESTS)]
        )

        total_time = time.perf_counter() - start_time

    latencies.sort()

    successful = len(latencies)

    p95 = (
        latencies[min(int(0.95 * successful), successful - 1)]
        if successful else 0
    )

    results = {
        "version": "synchronous",
        "total_requests": TOTAL_REQUESTS,
        "concurrency": CONCURRENCY,
        "successful_requests": successful,
        "failed_requests": errors,
        "average_latency_ms": round(
            statistics.mean(latencies), 2
        ) if successful else 0,
        "p95_latency_ms": round(p95, 2),
        "requests_per_second": round(
            successful / total_time, 2
        ),
        "total_time_seconds": round(total_time, 2)
    }

    print("\nSYNCHRONOUS BASELINE RESULTS")
    print(json.dumps(results, indent=4))

    evidence = Path("evidence")
    evidence.mkdir(exist_ok=True)

    with open(
        evidence / "sync_baseline.json",
        "w"
    ) as file:
        json.dump(results, file, indent=4)


if __name__ == "__main__":
    asyncio.run(main())
