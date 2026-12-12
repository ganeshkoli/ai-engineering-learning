# Week 1, Day 1 — Understanding AI Engineering

**Module:** 0 — Engineering environment and Python for AI  
**Lesson duration:** 60 minutes  
**Status:** Completed and reviewed  
**Assessment:** Initial quiz 5/5; architecture exercises and reinforcement questions reviewed.

## Learning objectives
1. Explain AI Engineering and distinguish it from adjacent roles.
2. Describe the layers of a modern AI application.
3. Explain the basic lifecycle of an LLM request.
4. Distinguish prompting, RAG and fine-tuning.
5. Distinguish a basic LLM application from a tool-using agent.
6. Identify where deterministic application controls are essential.

## 60-minute plan

| Time | Topic |
|---|---|
| 0–15 min | AI Engineering fundamentals and roles |
| 15–30 min | Technology stack and LLM architecture |
| 30–45 min | Distributed Systems Troubleshooting Assistant case study |
| 45–55 min | Exercises |
| 55–60 min | Knowledge assessment |

---

## 1. What is AI Engineering?

AI Engineering is the discipline of designing, developing, integrating, evaluating, deploying and maintaining software systems that use AI models to solve real-world problems.

The important word is **engineering**. Calling an LLM API is not, by itself, an engineered AI product. A dependable system also needs data pipelines, application logic, permissions, observability, evaluation, failure handling and lifecycle management.

### Traditional software vs AI-powered software

| Dimension | Traditional software | AI-powered software |
|---|---|---|
| Logic | Explicitly programmed rules | Some behavior learned by a model |
| Input | Often structured | Often includes unstructured text, images or audio |
| Output | Usually deterministic for fixed inputs/state | Often probabilistic |
| Testing | Assertions against expected outputs | Also quality, robustness and statistical evaluation |
| Failure modes | Bugs, invalid state, infrastructure failure | Also hallucinations, retrieval errors and model variability |
| Monitoring | Availability, latency, CPU, memory | Also tokens, cost, quality, model and tool behavior |

AI applications still rely on deterministic software for authentication, authorization, transactions, validation, business rules and safe tool boundaries.

### Adjacent roles

| Role | Primary focus |
|---|---|
| AI Researcher | New algorithms, architectures and learning methods |
| Data Scientist | Statistical analysis, experimentation and insights |
| ML Engineer | Model training pipelines, serving and ML infrastructure |
| Applied AI Engineer | End-to-end products using foundation models, retrieval, tools and AI infrastructure |

These roles overlap. This programme focuses on Applied AI Engineering while developing enough ML and deep learning knowledge to understand model behavior.

---

## 2. The AI application technology stack

A useful conceptual stack has six layers:

| Layer | Responsibility | Examples |
|---|---|---|
| Application | User interface | React, mobile app |
| Orchestration | Coordinates model calls and workflows | Python, LangGraph |
| Model | Language, vision or other model inference | GPT, Claude, Llama |
| Knowledge | External information retrieval | Embeddings, RAG, vector search |
| Data | Durable application and source data | PostgreSQL, object storage |
| Infrastructure | Execution and operations | Docker, Kubernetes, cloud, GPUs |

### Component placement exercise — reference answer
- React: application layer.
- FastAPI: backend/API and application boundary.
- OpenAI model: model/inference layer.
- PostgreSQL: application data layer.
- Qdrant: knowledge/retrieval layer.
- LangGraph: orchestration/workflow layer.
- Docker: packaging and deployment infrastructure.

**LangGraph:** LangGraph is a framework for composing stateful workflows and agents as graphs. A graph contains nodes (operations), edges (transitions), conditional edges (branching), state (shared execution context) and optional checkpoints (persisted state for recovery/resumption). It coordinates operations; it does not replace the backend, model or database.

**Docker clarification:** A Python virtual environment isolates Python dependencies. A Docker container packages an application and its runtime dependencies into an isolated process environment while sharing the host OS kernel. A virtual machine virtualizes a complete guest OS.

---

## 3. Basic LLM application architecture

```mermaid
flowchart TD
    U["User"] --> API["Frontend / API Gateway"]
    API --> AUTH["Authentication and validation"]
    AUTH --> APP["AI application backend"]
    APP --> PROMPT["Prompt and context builder"]
    PROMPT --> LLM["LLM provider / model"]
    LLM --> VALID["Response validation"]
    VALID --> API
    API --> U
```

| Step | Component | Responsibility |
|---|---|---|
| 1 | User | Submits a question |
| 2 | API gateway | Receives request |
| 3 | Authentication | Identifies user and permissions |
| 4 | AI backend | Determines task and workflow |
| 5 | Context builder | Constructs model input |
| 6 | LLM | Generates output |
| 7 | Validation | Checks structure, policy and constraints |
| 8 | API | Returns response |

The LLM is one component. Trusted application code controls identity, permissions, persistence, retries, errors and delivery.

### What happens inside a language model?

```mermaid
flowchart TD
    A["Input messages"] --> B["Tokenizer"]
    B --> C["Token IDs"]
    C --> D["Token embeddings"]
    D --> E["Transformer layers"]
    E --> F["Next-token probability distribution"]
    F --> G["Decoding / sampling"]
    G --> H["Generated token"]
    H --> I{"Stop condition reached?"}
    I -->|No| E
    I -->|Yes| J["Final response"]
```

1. **Tokenization:** Text is mapped into token IDs using a tokenizer. A token can be a word, part of a word, punctuation or another unit.
2. **Embedding:** Token IDs are mapped to learned numerical vectors.
3. **Transformer layers:** Attention and feed-forward operations update representations using context.
4. **Next-token prediction:** The model produces scores/probabilities for possible next tokens.
5. **Decoding:** A token is selected according to the decoding configuration; generation continues until a stop condition.

Illustrative example only:

Input: `The capital of India is`

A model might assign a high probability to `Delhi`. Exact probabilities depend on the model, prompt and inference settings.

A language model generally generates text token by token. It is not a database query engine that guarantees a factual record. This contributes to the possibility of hallucination.

---

## 4. Prompting, RAG and fine-tuning

These are complementary techniques, not interchangeable solutions.

| Technique | Main purpose |
|---|---|
| Prompting | Guide the model's behavior for a request |
| RAG | Retrieve external knowledge and supply it as context |
| Fine-tuning | Adapt model behavior through additional training |

### RAG: ingestion and query paths

**Offline or background ingestion:**

```mermaid
flowchart TD
    A["Source documents"] --> B["Parse and extract text"]
    B --> C["Chunk text"]
    C --> D["Embedding model"]
    D --> E["Vector index"]
    C --> F["Text chunks and metadata"]
    F --> E
    A --> G["Durable original document store"]
```

**Runtime query:**

```mermaid
flowchart TD
    Q["User question"] --> QE["Create query embedding"]
    QE --> S["Similarity / hybrid search"]
    V["Vector index"] --> S
    S --> R["Retrieve relevant text chunks"]
    R --> P["Build prompt with context and citations"]
    P --> L["LLM"]
    L --> O["Grounded response"]
```

Key terms:
- Embedding: text or another supported input → numerical vector.
- Retrieval: find matching records and associated text.
- Context injection: include retrieved text in model input.
- Generation: model produces a response using the supplied context.

There is no standard mandatory "de-embedding" step. Embeddings are not ordinarily decoded back into their original source text.

### What should Qdrant store?

A vector collection can store vectors, point IDs and payload metadata. Payload may include text chunks, document IDs, tenant IDs, source paths, timestamps and access attributes. It is also valid to keep full source documents in durable object storage and keep only searchable chunks/metadata in the vector index.

Simplified illustrative record:

```python
point = {
    "id": "chunk-101",
    "vector": [0.12, 0.45, 0.78, 0.21],  # illustrative only
    "payload": {
        "text": "Scheduler jobs are delayed due to database locks.",
        "document_id": "runbook-12",
        "service": "scheduler",
        "tenant_id": "tenant-a"
    }
}
```

### Enterprise RAG authorization

Authorization must be enforced by trusted backend code and retrieval filters. Do not rely on a prompt telling the LLM not to expose restricted documents.

A simplified illustrative retrieval call:

```python
results = qdrant.search(
    collection_name="engineering_docs",
    query_vector=query_embedding,
    query_filter=employee_access_filter
)
```

The actual client method and filter schema depend on the Qdrant client/API version. Build the filter from the authenticated user's trusted permissions, not arbitrary prompt text.

---

## 5. Chatbot vs agent

A simple LLM application may receive a question, call a model and return an answer.

An agentic workflow can select tools, execute operations, inspect results and decide what to do next.

```mermaid
flowchart TD
    U["User task"] --> A["Agent / orchestrator"]
    A --> M["LLM"]
    M --> D{"Tool needed?"}
    D -->|No| R["Final response"]
    D -->|Yes| T["Select and validate tool"]
    T --> X["Execute API / database operation"]
    X --> O["Observe tool result"]
    O --> A
```

Example: a chatbot may explain what a connection timeout means. An investigation agent may query service health, fetch logs, query job statistics, compare evidence and prepare a report.

Agents add complexity, latency, cost and security considerations. Use a deterministic workflow when it solves the problem more simply.

---

## 6. Case study — Distributed Systems Troubleshooting Assistant

### Problem
An engineer asks: "Why are jobs getting delayed in our distributed scheduler?"

A possible architecture:

```mermaid
flowchart TD
    U["Software engineer"] --> UI["React UI"]
    UI --> API["FastAPI backend"]
    API --> AUTH["Identity and access control"]
    AUTH --> ORCH["AI orchestrator"]
    ORCH --> LLM["LLM"]
    ORCH --> RAG["Documentation retrieval"]
    ORCH --> TOOLS["Controlled diagnostic tools"]
    RAG --> DOCS["Runbooks and architecture docs"]
    RAG --> VDB["Vector index"]
    TOOLS --> LOG["Log search API"]
    TOOLS --> MET["Metrics API"]
    TOOLS --> DB["Read-only database API"]
    DOCS --> LLM
    LOG --> LLM
    MET --> LLM
    DB --> LLM
    LLM --> VALID["Evidence and schema validation"]
    VALID --> REPORT["Incident report"]
    REPORT --> UI
```

Suppose available evidence shows:
- Queue depth increased.
- Worker utilization is high.
- Database query latency increased.
- A runbook documents a known scheduler bottleneck.

A responsible answer might say:

"The available evidence suggests increased database latency may be contributing to scheduler delays. Queue depth and worker utilization are also elevated. Further investigation should examine long-running transactions and worker throughput."

The wording communicates uncertainty rather than claiming an unsupported root cause.

### Senior engineering questions

| Question | Design concern |
|---|---|
| Who may access logs? | Authentication and authorization |
| Can the model access production DB directly? | Tool boundaries and least privilege |
| What if the model invents a root cause? | Evidence validation and abstention |
| What if the model API is unavailable? | Timeouts, bounded retry and fallback |
| What if an investigation takes 45 seconds? | Asynchronous job architecture |
| How do we measure accuracy? | Evaluation datasets and metrics |
| How do we control cost? | Token budgets, caching and model selection |
| How do we audit actions? | Structured logs and traces |

---

## 7. AI answer validation

A model answer is a hypothesis, not a fact.

Validation should occur at multiple levels:

1. **Structural validation:** JSON/schema validation, required fields and types.
2. **Evidence validation:** Check that cited log lines or retrieved snippets exist and support the claim.
3. **Business-rule validation:** Check service, tenant, job identity, time range and permitted actions.
4. **System evaluation:** Test against historical incidents and expected outcomes.
5. **Human review:** Require approval for consequential actions.

Example expected report:

```json
{
  "possible_root_cause": "Database lock contention",
  "evidence": [
    "Lock wait timeout exception",
    "Multiple transactions waiting"
  ],
  "recommended_actions": [
    "Inspect long-running transactions",
    "Review transaction boundaries"
  ]
}
```

A Pydantic model can validate structure, but schema validity alone does not prove factual correctness.

### Incorrect-answer troubleshooting

| Failure cause | Likely engineering response |
|---|---|
| Wrong source documents | Fix data quality |
| Missing context | Improve retrieval coverage |
| Irrelevant chunks | Improve chunking, search and reranking |
| Ambiguous instructions | Improve prompts and task definitions |
| Unsupported claims | Evidence checks and abstention |
| Incorrect tool output | Fix the tool implementation |
| Poor task-specific behavior | Evaluate whether fine-tuning is justified |

Fine-tuning is not an automatic factuality fix. RAG primarily supplies external knowledge; fine-tuning adapts learned behavior; prompting guides a request; evaluation measures actual outcomes.

---

## 8. Reliability concepts

### Retry with backoff

For transient failures, use bounded exponential backoff with jitter, appropriate timeouts and retry limits. Do not blindly retry every error or duplicate a non-idempotent operation.

Illustrative schedule:
- Attempt 1: immediate.
- Attempt 2: wait approximately 1 second.
- Attempt 3: wait approximately 2 seconds.
- Attempt 4: wait approximately 4 seconds.
- Then return a controlled failure.

Jitter randomizes delays to reduce synchronized retry spikes.

### Invalid structured output

Preferred approach:
1. Request schema-constrained output when supported.
2. Validate in application code.
3. Retry a bounded correction step if appropriate.
4. Return a controlled error if output remains invalid.

Fine-tuning is not the first response to malformed JSON.

### Duplicate request and idempotency

If a user clicks five times, five LLM calls and five reports may be created unless the backend prevents duplicates.

Use an idempotency key, durable job record and request deduplication. If an identical job is already running, return its existing job ID. Reuse completed results only when input, evidence version, authorization and model configuration make it safe.

### Asynchronous job model

For a long-running investigation:

```mermaid
flowchart TD
    U["User"] --> API["FastAPI"]
    API --> IDEM["Idempotency check"]
    IDEM --> DB["Persist job"]
    DB --> Q["Durable queue"]
    DB --> EXIST["Return existing job ID"]
    Q --> W["Worker"]
    W --> AI["Run AI investigation"]
    AI --> STORE["Persist result"]
    STORE --> STATUS["Status/result endpoint"]
    STATUS --> U
```

Possible job states: PENDING, RUNNING, COMPLETED and FAILED.

A production implementation should also consider cancellation, retryable/permanent failures, stuck-job recovery, queue redelivery, transactional outbox, result retention and audit logs.

### Security
- Authenticate the user.
- Derive tenant and permission context from trusted identity.
- Enforce authorization in backend code and retrieval filters.
- Restrict tools to least-privilege operations.
- Revalidate permissions before sensitive actions.
- Log and audit access.
- Never rely solely on model instructions as a security boundary.

---

## 9. Exercises and learner responses

### Exercise 1 — Architecture classification

Components: React, FastAPI, OpenAI model, PostgreSQL, Qdrant, LangGraph and Docker.

**Learner response and review:**
- React — customer interaction; correct.
- FastAPI — REST backend and validation boundary; correct.
- OpenAI model — model used by the AI backend; correct.
- PostgreSQL — structured application data; correct.
- Qdrant — vector database; correct with refinement: stores vectors, IDs and payload metadata, and may store text chunks. Original files can live in object storage.
- LangGraph — initially unsure; subsequently explained as graph-based stateful workflow orchestration.
- Docker — container packaging; correct. Distinguished from Python virtual environments and VMs.

### Exercise 2 — Internal documentation assistant

**Learner response and review:**
- Documents can live in a repository/object store, with searchable chunks indexed in a vector database.
- At query time, embed the question, retrieve relevant records and pass the associated text/context to the LLM.
- Direct LLM calls lack private company context unless that context is supplied.
- Enforce employee identity and permissions in trusted backend code.

**Refinement:** Retrieve actual relevant text chunks plus source metadata. Do not confuse embeddings with reversible document encodings. Apply authorization during retrieval, not only after generation.

### Exercise 3 — Failed-job diagnosis

**Learner response and review:**
- Job status and structured error codes should come from deterministic database/API checks.
- Retrieve relevant logs and traceback using trusted tools.
- Pass relevant evidence to the LLM for interpretation.

**Refinement:** Validate response structure, verify claims against retrieved evidence, enforce business rules and evaluate on known incidents. Use human review for high-impact recommendations.

### Exercise 4 — Failure scenarios

| Scenario | Learner response | Review |
|---|---|---|
| API timeout | Retry with backoff and limits | Correct; add jitter, timeout and idempotency considerations |
| Invalid JSON | Validate, retry and improve format instructions | Correct; prefer schema-constrained output where available |
| Incorrect answer | Fine-tune | Refined: first diagnose data, retrieval, prompt, tools and evidence quality; fine-tune only when justified |
| Same request five times | Initially unsure | Explained idempotency, deduplication and safe caching |
| Restricted information | Block unauthorized user | Correct; enforce identity and permissions throughout the system |

### Reinforcement questions

**Q1 — RAG architecture:** Learner correctly chose ingestion, vector indexing, query embedding, retrieval and context injection rather than sending all documents to the model. Refined to retrieve text chunks, metadata and source references.

**Q2 — Insufficient evidence:** Learner correctly chose a qualified answer explaining that evidence is insufficient. This is grounded generation with abstention.

**Q3 — Long-running request:** Learner correctly chose asynchronous job processing with durable state, request IDs and caching. Refined duplicate handling to return an existing job ID where appropriate.

---

## 10. Knowledge assessment

Initial multiple-choice quiz: **5/5**

Topics tested:
1. AI Engineer responsibilities.
2. Purpose of RAG.
3. Tokenization.
4. Agent vs basic chatbot.
5. Trusted authentication and authorization boundaries.

### Day 1 learning record

**Status: Completed and reviewed**

Key takeaways:
- AI Engineering is end-to-end system engineering around probabilistic models.
- The model is only one component of an AI application.
- RAG retrieves text and supplies context; embeddings are not normally decoded back into source documents.
- Vector databases index representations and metadata for search.
- LangGraph coordinates stateful agent/workflow execution.
- Trusted backend code remains responsible for security and business rules.
- AI responses require structural and evidence validation.
- Idempotency and durable asynchronous job processing apply to AI workflows just as they do to distributed systems.

---

## 11. Free references

- [3Blue1Brown — Linear Algebra](https://www.3blue1brown.com/topics/linear-algebra)
- [StatQuest](https://www.youtube.com/@statquest)
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/)
- [OpenAI Developer Documentation](https://platform.openai.com/docs)
- [Microsoft Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
- [LangGraph documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [MCP documentation](https://modelcontextprotocol.io/)
- [Qdrant documentation](https://qdrant.tech/documentation/)

## 12. Next lesson

**Week 1, Day 2 — Python for AI Engineering**

Planned topics:
- Why Python is widely used in AI engineering.
- Python execution and memory fundamentals.
- Core collections and data handling.
- Functions, typing, generators and decorators.
- Synchronous vs asynchronous execution.
- `asyncio`, `async` and `await`.
- Virtual environments and dependency management.
- How Python integrates with LLM APIs.

**Practical deliverable:** An asynchronous Python application that simulates concurrent AI API requests and handles validation, timeouts and failures.

---

*Examples are illustrative. Verify current API and library syntax against official documentation when implementing.*
