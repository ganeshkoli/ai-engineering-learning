"""Week 1, Day 2 — concurrent mock LLM requests.

This uses only the Python standard library. It simulates network latency with
asyncio.sleep; it does not call a real model provider.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from time import perf_counter


@dataclass(frozen=True)
class MockResponse:
    request_id: str
    text: str
    attempts: int


async def mock_llm_request(
    request_id: str,
    delay_seconds: float,
    *,
    fail_first_attempt: bool,
    attempt: int,
) -> str:
    """Simulate an asynchronous model API request."""
    await asyncio.sleep(delay_seconds)

    # Simulate a transient provider error on the first attempt.
    if fail_first_attempt and attempt == 1:
        raise RuntimeError("Simulated transient provider error")

    return f"Generated response for {request_id}"


async def call_with_retries(
    request_id: str,
    delay_seconds: float,
    semaphore: asyncio.Semaphore,
    *,
    fail_first_attempt: bool = False,
    max_attempts: int = 2,
    timeout_seconds: float = 0.8,
) -> MockResponse:
    """Call the mock service with bounded concurrency, timeout and retry."""
    for attempt in range(1, max_attempts + 1):
        try:
            # The semaphore limits how many requests are in flight at once.
            async with semaphore:
                text = await asyncio.wait_for(
                    mock_llm_request(
                        request_id,
                        delay_seconds,
                        fail_first_attempt=fail_first_attempt,
                        attempt=attempt,
                    ),
                    timeout=timeout_seconds,
                )

            return MockResponse(
                request_id=request_id,
                text=text,
                attempts=attempt,
            )

        except (TimeoutError, RuntimeError) as exc:
            if attempt == max_attempts:
                raise RuntimeError(
                    f"{request_id} failed after {attempt} attempts: {exc}"
                ) from exc

            # Small bounded exponential backoff for this demonstration.
            backoff_seconds = 0.1 * (2 ** (attempt - 1))
            await asyncio.sleep(backoff_seconds)

    # Defensive guard; the loop always returns or raises.
    raise RuntimeError(f"{request_id} ended unexpectedly")


async def main() -> None:
    max_concurrent_requests = 3
    semaphore = asyncio.Semaphore(max_concurrent_requests)

    requests = [
        ("req-01", 0.30, False),
        ("req-02", 0.20, False),
        ("req-03", 0.10, True),   # fails once, then succeeds
        ("req-04", 0.40, False),
        ("req-05", 0.15, False),
        ("req-06", 1.10, False),  # exceeds the 0.8-second timeout
    ]

    start = perf_counter()

    results = await asyncio.gather(
        *(
            call_with_retries(
                request_id,
                delay,
                semaphore,
                fail_first_attempt=fail_first,
                max_attempts=2,
                timeout_seconds=0.8,
            )
            for request_id, delay, fail_first in requests
        ),
        return_exceptions=True,
    )

    elapsed = perf_counter() - start
    print(f"Elapsed time: {elapsed:.2f}s")

    for result in results:
        if isinstance(result, Exception):
            print(f"ERROR: {result}")
        else:
            print(
                f"OK: {result.request_id}; "
                f"attempts={result.attempts}; text={result.text}"
            )


if __name__ == "__main__":
    asyncio.run(main())
