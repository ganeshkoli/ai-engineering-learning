# Week 1, Day 2 — Python for AI Engineering

**Module:** 0 — Engineering environment and Python for AI  
**Lesson duration:** 60 minutes  
**Status:** Published; learner practice and review pending  
**Prerequisites:** Week 1, Day 1 — AI Engineering Foundations  
**Recommended Python:** Python 3.11 or newer, subject to compatibility with the libraries you choose.

## Learning objectives

By the end of this lesson, you should be able to:
1. Explain why Python is widely used in AI application engineering.
2. Describe Python's execution model and its object/reference model.
3. Choose appropriate Python collections for common application data.
4. Explain the role and limitations of type hints, dataclasses and runtime validation.
5. Distinguish synchronous execution, concurrency and parallelism.
6. Explain how `async`, `await` and the event loop help with I/O-bound workloads.
7. Run an asynchronous mock LLM client with bounded concurrency, timeout handling and a retry.

## One-hour plan

| Time | Activity |
|---|---|
| 0–10 min | Python's role in the AI engineering stack |
| 10–20 min | Execution model, object references and mutability |
| 20–30 min | Collections, typing and data validation |
| 30–42 min | Sync vs async, concurrency and the event loop |
| 42–55 min | Hands-on concurrent mock LLM requests |
| 55–60 min | Knowledge check and learning log |

---

## 1. Why Python in AI Engineering?

Python is a productive integration language for AI systems because it has:
- A mature scientific stack: NumPy, Pandas, SciPy and visualization libraries.
- Deep learning frameworks: PyTorch and TensorFlow.
- Model ecosystems: Hugging Face Transformers and related tooling.
- Application frameworks: FastAPI and many API/worker libraries.
- Data and retrieval integrations: database drivers, vector database clients and document parsers.
- A large ecosystem of examples, research implementations and community support.

Python is not necessarily the fastest language for every operation. Model inference may run in optimized native code, GPU kernels or a remote service. Python often coordinates the workflow around those components.

### Where Python fits in our future projects

| Responsibility | Likely Python role |
|---|---|
| API backend | FastAPI routes, validation and business logic |
| Model access | Call hosted model APIs or local inference servers |
| RAG ingestion | Parse documents, chunk text and create embeddings |
| Retrieval | Call Qdrant/pgvector and assemble context |
| Agent workflow | Coordinate tools, state and model calls |
| Background work | Workers, queues and async I/O |
| Evaluation | Run datasets, metrics and regression tests |

**Engineering takeaway:** Python is the orchestration and application layer; heavy numerical computation may be performed by optimized native libraries or accelerators.

---

## 2. How Python executes code

At a high level, for the common CPython implementation:

1. Python source is parsed and compiled to bytecode.
2. The Python virtual machine executes bytecode.
3. Runtime objects are created and referenced as the program executes.
4. Imported packages provide reusable functionality.

This is a useful mental model, not a promise that every Python implementation uses identical internals.

Example:

```python
price = 100
tax_rate = 0.18
total = price * (1 + tax_rate)
print(total)
```

Python determines object types at runtime. A name such as `price` refers to an object; the name itself is not a fixed typed storage slot.

### Names, objects and references

```python
first = [10, 20]
second = first

second.append(30)

print(first)   # [10, 20, 30]
print(second)  # [10, 20, 30]
```

Both names refer to the same list object. Assigning `second = first` did not create a copy.

This matters in application code when passing mutable dictionaries/lists between functions, storing request state, or modifying shared objects.

### Mutable vs immutable objects

| Usually immutable | Mutable |
|---|---|
| int | list |
| float | dict |
| bool | set |
| str | bytearray |
| tuple (the tuple structure itself) | custom mutable objects |

A tuple cannot have its element references replaced, but it may contain a mutable object. Immutability is not automatically deep.

Example:

```python
settings = {"model": "example-model", "temperature": 0.2}
same_settings = settings
same_settings["temperature"] = 0.5

print(settings["temperature"])  # 0.5
```

When you need an independent copy, choose a deliberate copy strategy:
- `dict.copy()` / `list.copy()`: shallow copy.
- `copy.deepcopy()`: recursively copies many nested objects, with caveats for custom objects and resources.

Use `is` for identity checks (for example, `value is None`) and `==` for value equality.

### Why this matters in AI services

A request object may contain:
- User identity and tenant information.
- Prompt messages.
- Retrieved document chunks.
- Tool results.
- Model configuration.

Accidentally mutating shared request data can cause cross-request contamination or very difficult bugs. Prefer explicit ownership, immutable data structures where suitable, and copies when shared mutable state must be isolated.

---

## 3. Core collections used in AI applications

| Type | Use it for | Example |
|---|---|---|
| `list` | Ordered sequence of items | Retrieved document chunks |
| `tuple` | Fixed ordered grouping | Coordinates or fixed config values |
| `dict` | Key/value lookup | JSON request or model response |
| `set` | Unique values and membership checks | Allowed tool names |
| `str` | Text | Prompt or document chunk |
| `None` | Missing/absent value | Optional field not supplied |

### Practical examples

```python
messages = [
    {"role": "system", "content": "You are a support assistant."},
    {"role": "user", "content": "Why did job 123 fail?"}
]

allowed_tools = {"search_logs", "get_job_status", "get_metrics"}

job = {
    "job_id": "123",
    "status": "FAILED",
    "error_code": "DB_TIMEOUT",
    "tenant_id": "tenant-a"
}

if "search_logs" in allowed_tools:
    print("Tool is permitted by this local allow-list")
```

### Choosing a collection

- Use a list when order matters or duplicates are meaningful.
- Use a tuple for a fixed grouping that should not be structurally modified.
- Use a dictionary for lookup by a known key.
- Use a set when uniqueness or fast membership checks are important.

At a high level, dictionary/set membership is usually average O(1), while searching a list by value is O(n). These are typical complexity characteristics, not absolute latency guarantees.

### JSON and Python

JSON objects map naturally to Python dictionaries, and JSON arrays map to lists. But JSON has a smaller type system than Python. For example, JSON has no native datetime, set, tuple or custom class type. APIs should serialize those values explicitly.

---

## 4. Type hints, dataclasses and validation

Python type hints communicate intended types to developers, IDEs, linters and static type checkers.

```python
def build_prompt(question: str, context: list[str]) -> str:
    return f"Context: {context}\nQuestion: {question}"
```

Important: type hints are not automatically enforced at runtime by Python.

### Dataclasses

Dataclasses reduce boilerplate for classes that primarily hold data.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class RetrievedChunk:
    document_id: str
    text: str
    score: float
```

`frozen=True` prevents normal attribute reassignment. It does not recursively freeze mutable objects stored in fields, nor does a dataclass automatically validate that runtime values match annotations.

### Pydantic

For API boundaries and untrusted input, runtime validation is important. Pydantic can parse and validate data against declared models.

```python
from pydantic import BaseModel, Field

class InvestigationRequest(BaseModel):
    job_id: str = Field(min_length=1)
    tenant_id: str = Field(min_length=1)
    include_logs: bool = True
```

Think of the differences like this:

| Tool | Main responsibility |
|---|---|
| Type hints | Communicate expected types |
| Static type checker | Find many type inconsistencies before runtime |
| Dataclass | Convenient data container |
| Pydantic model | Runtime parsing and validation |

Do not confuse type annotation with authorization. A validated `tenant_id` string does not prove the user is allowed to access that tenant. Authorization must use trusted identity and policy checks.

---

## 5. Synchronous vs asynchronous programming

This is an essential topic for AI backends because an application may spend much of its time waiting for:
- An LLM API response.
- A database query.
- A vector database search.
- A log-search API.
- An object storage download.

### Synchronous execution

A synchronous function runs until it returns or blocks. If it waits for a network response, the current thread cannot use that time to progress another synchronous task unless additional threads/processes or other mechanisms are introduced.

```python
import time

def call_service(name: str, delay: float) -> str:
    time.sleep(delay)  # blocks this thread
    return f"{name} completed"

def main():
    for name in ["A", "B", "C"]:
        print(call_service(name, 1.0))

if __name__ == "__main__":
    main()
```

Three sequential waits of approximately one second take roughly three seconds, excluding overhead.

### Asynchronous execution

With async I/O, a coroutine can suspend while waiting for an asynchronous operation. The event loop can run another ready task during that wait.

```python
import asyncio

async def call_service(name: str, delay: float) -> str:
    await asyncio.sleep(delay)  # simulate non-blocking I/O
    return f"{name} completed"

async def main():
    results = await asyncio.gather(
        call_service("A", 1.0),
        call_service("B", 1.0),
        call_service("C", 1.0),
    )
    print(results)

if __name__ == "__main__":
    asyncio.run(main())
```

The three waits overlap; elapsed time is approximately one second plus overhead.

### Concurrency vs parallelism

- **Concurrency:** Multiple tasks make progress over overlapping periods. They may take turns.
- **Parallelism:** Multiple operations execute at the same instant, typically on multiple CPU cores or accelerators.

Asyncio is primarily a concurrency mechanism for I/O-bound work. It does not make CPU-heavy Python code automatically run in parallel.

### How the event loop works

```mermaid
flowchart TD
    A["Start event loop"] --> B["Run ready coroutine"]
    B --> C{"Does it await pending I/O?"}
    C -->|No| D["Continue current coroutine"]
    D --> B
    C -->|Yes| E["Suspend coroutine"]
    E --> F["Run another ready task / wait for I/O"]
    F --> G["I/O completes"]
    G --> H["Schedule suspended task"]
    H --> B
```

Key concepts:
- `async def`: defines a coroutine function.
- Calling it creates a coroutine object; it does not by itself run it to completion.
- `await`: waits for an awaitable and may suspend the current coroutine.
- `asyncio.run(main())`: creates and runs an event loop for a top-level async program.
- `asyncio.gather(...)`: runs multiple awaitables concurrently and collects results.
- `asyncio.Semaphore(n)`: limits how many tasks can enter a protected section at once.
- `asyncio.wait_for(..., timeout=...)`: applies a timeout to an awaitable.

### Important trap: async syntax does not make blocking code non-blocking

This still blocks the event loop:

```python
import asyncio
import time

async def bad_example():
    time.sleep(2)  # blocking call — do not do this in async code
```

Use an asynchronous library for network/database I/O. For a blocking function that cannot be replaced, consider offloading it with `asyncio.to_thread()` when appropriate. CPU-bound Python work may need a process pool or a separate worker/service.

### Which concurrency tool should I use?

| Workload | Common approach |
|---|---|
| Many network/API waits | asyncio with async clients |
| Blocking library call | Thread offload or worker thread |
| CPU-heavy Python calculation | Process pool or separate compute worker |
| GPU model inference | Appropriate model-serving/GPU runtime |
| Durable long-running business job | Background worker and durable queue |

The right choice depends on the work, library support, deployment and operational requirements.

---

## 6. Hands-on lab — concurrent mock LLM calls

The script in [exercises/week-01/day-02_async_concurrency.py](exercises/week-01/day-02_async_concurrency.py) uses only Python's standard library.

It demonstrates:
- Concurrent simulated API calls.
- Bounded concurrency with a semaphore.
- A timeout per request.
- A retry after a simulated transient failure.
- Independent failure reporting using `asyncio.gather(..., return_exceptions=True)`.

### Run it

From the repository root:

```bash
python --version
python exercises/week-01/day-02_async_concurrency.py
```

No API key or external service is required. It uses `asyncio.sleep()` to simulate network latency, not a real LLM call.

### Lab questions

1. Change the semaphore limit from 3 to 1. What happens to total elapsed time?
2. Change it from 3 to 6. Does the simulated workload finish faster? Why?
3. Increase one request's delay beyond the timeout. What result is reported?
4. Disable the transient failure. How does the attempt count change?
5. Replace `asyncio.sleep()` with `time.sleep()` inside the mock async function. Observe what happens and explain why it is incorrect.
6. Add a maximum concurrency counter and prove that the semaphore is respected.

### Expected observations

- With concurrency limit 1, the simulated requests are effectively serialized.
- With a larger limit, independent waits overlap, though actual systems also have provider rate limits and connection limits.
- A timeout cancels the awaited operation managed by `wait_for`; external side effects may still require idempotency and careful design.
- A retry should be bounded and used only for errors considered transient.
- A semaphore limits in-flight work; it is not a substitute for provider quota/rate limiting.

---

## 7. Environment setup

For this standard-library lab, no third-party package is necessary.

Create an isolated environment for later lessons:

**macOS/Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

**Windows PowerShell**
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

Check the interpreter:
```bash
python --version
python -c "import sys; print(sys.executable)"
```

Useful files:
- `.venv/`: local virtual environment; do not commit it.
- `.gitignore`: should exclude `.venv/`, `__pycache__/`, `.pytest_cache/` and local secrets.
- `pyproject.toml` or a requirements file: record direct dependencies for a project when third-party packages are introduced.

Do not commit API keys, tokens, private configuration or real employer data.

---

## 8. Exercises

### Exercise A — Object references
Predict the output and explain why:

```python
first = {"tools": ["search", "metrics"]}
second = first
second["tools"].append("logs")
print(first)
```

Then create a separate copy and demonstrate how to avoid mutating the original top-level dictionary. Explain the difference between a shallow and deep copy.

### Exercise B — Choose a data structure
For each requirement, select a list, tuple, set or dictionary and explain your choice:
1. Keep chat messages in order.
2. Ensure each permitted tool name appears only once.
3. Look up a job by job ID.
4. Store a fixed latitude/longitude pair.

### Exercise C — Types and validation
Create a `JobRequest` data model with:
- `job_id`: non-empty string.
- `tenant_id`: non-empty string.
- `include_logs`: boolean, default `True`.

Explain which checks are provided by type hints and which require runtime validation. If Pydantic is not installed, first write the type-hinted dataclass, then add Pydantic in a later environment lesson.

### Exercise D — Async reasoning
Explain:
1. Why does `async def` not mean that the function runs on a new thread?
2. What happens when a coroutine awaits network I/O?
3. Why does `time.sleep()` block an event loop?
4. Why is asyncio usually useful for I/O-bound work rather than CPU-bound Python loops?

### Exercise E — Lab extension
Run the provided script and answer the six lab questions. Include your observed elapsed times and explain why results may vary between runs.

---

## 9. Knowledge assessment

Answer without copying the notes. We will review your reasoning and code.

1. In Python, what is the difference between a variable name and the object it refers to?
2. Why can modifying `second` also change the object observed through `first` after `second = first`?
3. When would you choose a dictionary over a list? Give an AI application example.
4. Do Python type hints enforce runtime validation? What would you use for API input validation?
5. Explain concurrency vs parallelism in your own words.
6. What does `await` allow the event loop to do?
7. Why is `time.sleep()` unsafe inside an async coroutine?
8. What does a semaphore protect in the lab?
9. Why should retries be bounded?
10. In a production AI application, why is an async HTTP request not the same as a durable background job?

### Day 2 completion criteria
- [ ] Explain Python's role in the AI stack.
- [ ] Explain object references and mutable vs immutable objects.
- [ ] Choose suitable collections for simple application data.
- [ ] Distinguish type hints, dataclasses and runtime validation.
- [ ] Explain sync, async, concurrency and parallelism.
- [ ] Run and modify the concurrent mock LLM script.
- [ ] Answer the knowledge assessment.

---

## 10. Free references

Primary references:
- [The Python Tutorial](https://docs.python.org/3/tutorial/)
- [Python Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python typing](https://docs.python.org/3/library/typing.html)
- [Python dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [Python virtual environments](https://docs.python.org/3/library/venv.html)
- [asyncio documentation](https://docs.python.org/3/library/asyncio.html)
- [How asyncio works](https://docs.python.org/3/howto/asyncio.html)
- [Concurrent execution choices](https://docs.python.org/3/library/concurrency.html)
- [Coroutines and tasks](https://docs.python.org/3/library/asyncio-task.html)
- [FastAPI — Concurrency and async/await](https://fastapi.tiangolo.com/async/)

Suggested reading order: Python tutorial sections on data structures and modules; then the asyncio conceptual guide; then the concurrency overview. The official asyncio guide explains how the event loop schedules tasks and why blocking calls stall other work.

---

## 11. Next lesson

**Week 1, Day 3 — Python collections and data handling**

Planned topics:
- Lists, tuples, dictionaries and sets in depth.
- Comprehensions and common iteration patterns.
- Sorting, grouping, filtering and transformations.
- JSON parsing and serialization.
- Working with nested API payloads.
- Defensive handling of missing and malformed data.
- Practical exercise: normalize log events and group them by job ID and error code.

**Practical deliverable:** A small Python log-processing module that converts raw JSON events into structured records suitable for later AI retrieval and analysis.

---

*Examples are educational and use simulated data. Verify current library/API details against official documentation before production use.*
