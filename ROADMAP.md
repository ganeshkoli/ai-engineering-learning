# AI Engineering Mastery Programme — Roadmap

**Learner profile:** Experienced software engineer pursuing Applied AI Engineering and applying AI to enterprise systems.  
**Commitment:** 1 hour/day, approximately 7 hours/week.  
**Target:** 36 weeks (approximately 252 focused hours).  
**Learning mode:** Sequential; fundamentals + implementation + research papers.

> This plan targets a strong applied AI engineering foundation and a portfolio of working systems. It is not a promise of mastery across every AI research discipline.

## Learning principles
1. Fundamentals before frameworks.
2. Understand data flow and model behavior before adopting abstractions.
3. Keep business rules, authentication and authorization in trusted deterministic code.
4. Treat model output as probabilistic; validate it.
5. Learn through implementation, debugging, evaluation and system design.
6. Prefer free official resources, open-source tools and local/free notebook execution.

## Daily one-hour pattern

| Activity | Time |
|---|---:|
| Concept and notes | 15 min |
| Video, lecture or documentation | 15 min |
| Coding and experimentation | 20 min |
| Revision and learning log | 10 min |

Suggested weekly rhythm: Monday/Tuesday concepts; Wednesday lecture; Thursday mathematics, architecture or paper reading; Friday coding; Saturday exercises/project; Sunday revision and assessment. Use catch-up days whenever needed.

# Curriculum index

## Stage 1 — Foundations (Weeks 1–7)

### Module 0 — Engineering environment and Python for AI (Weeks 1–2)
- Python refresh: data structures, comprehensions, functions, OOP, typing, dataclasses and Pydantic.
- Iterators, generators, decorators, context managers, exceptions and logging.
- Async programming: asyncio, tasks, cancellation, concurrency and I/O-bound work.
- NumPy, Pandas and basic visualization.
- Virtual environments, dependency management, Jupyter/Colab, Git, CLI and environment variables.
- HTTP, JSON, REST APIs and FastAPI foundations.
- **Deliverable:** Validated asynchronous Python API that calls a mock service, handles failures and logs requests.

### Module 1 — Mathematics and statistics for AI (Weeks 3–4)
- Scalars, vectors, matrices, tensors, dimensions and matrix multiplication.
- Dot product, norms, cosine similarity, vector spaces and geometric intuition.
- Derivatives, partial derivatives, chain rule, gradients and gradient descent.
- Probability, conditional probability, Bayes' theorem and common distributions.
- Mean, variance, sampling, likelihood and maximum likelihood estimation.
- Loss functions, learning rates, SGD, Adam and regularization.
- **Deliverable:** Implement linear regression and gradient descent with NumPy.

### Module 2 — AI, machine learning and deep learning (Weeks 5–7)
- AI vs ML vs deep learning vs generative AI.
- Supervised, unsupervised and reinforcement learning (conceptual introduction).
- Classification, regression, clustering and dimensionality reduction.
- Train/validation/test splits, leakage, overfitting, underfitting and feature engineering.
- Decision trees, random forests and gradient boosting.
- Perceptrons, multilayer networks, activations, forward pass, backpropagation and optimizers.
- PyTorch tensors, autograd, datasets, dataloaders and training loops.
- Evaluation metrics and error analysis.
- **Deliverable:** Train and evaluate a small PyTorch classifier; document metrics and failure cases.

## Stage 2 — LLM Engineering (Weeks 8–15)

### Module 3 — NLP and Transformer architecture (Weeks 8–10)
- Text normalization, tokenization, vocabulary and token IDs.
- One-hot representations, Word2Vec, GloVe and contextual embeddings.
- RNN, LSTM and GRU concepts and limitations.
- Attention, self-attention, cross-attention, Q/K/V and scaled dot-product attention.
- Multi-head attention, positional information, residual connections and normalization.
- Encoder, decoder, encoder-decoder and causal decoder architectures.
- GPT vs BERT vs T5; causal vs bidirectional attention.
- **Deliverable:** Implement key attention operations and inspect a small Transformer.

### Module 4 — Large language models (Weeks 11–13)
- Foundation models, pretraining and next-token prediction.
- Tokenizers, vocabulary, parameters, context windows and inference.
- Sampling, temperature, top-k, top-p and stopping criteria.
- Instruction tuning, supervised fine-tuning, preference optimization and RLHF concepts.
- Open-weight vs hosted models; model selection and benchmarking.
- Quantization, local inference, GPU/CPU trade-offs and model limitations.
- Hallucinations, non-determinism and limits of model-reported confidence.
- **Deliverable:** Run an open model locally or in a free notebook; compare tokenization and decoding settings.

### Module 5 — LLM application engineering (Weeks 14–15)
- Model APIs/SDKs, request/response lifecycle and model configuration.
- Prompt design, system/developer/user messages, few-shot examples and templates.
- Structured outputs, JSON Schema, Pydantic and schema validation.
- Function/tool calling, streaming and asynchronous requests.
- Context and conversation management; token counting and cost estimation.
- Timeouts, retries with backoff/jitter, rate limiting, caching and fallbacks.
- **Deliverable:** API-backed assistant with streaming, structured output, tool calling and safe error handling.

## Stage 3 — Knowledge systems (Weeks 16–21)

### Module 6 — Embeddings, vector databases and semantic search (Weeks 16–18)
- Embeddings and embedding model selection; dimensions and compatibility.
- Dense vs sparse representations, similarity and distance metrics.
- Chunking: fixed, recursive and semantic; overlap and metadata.
- Vector indexing and approximate nearest-neighbour concepts.
- HNSW and IVF at a conceptual level.
- Vector databases: Qdrant, pgvector, FAISS and Chroma.
- Keyword search, BM25, hybrid retrieval, metadata filtering and reranking.
- **Deliverable:** Semantic search service with metadata filters, relevance tests and a baseline comparison.

### Module 7 — Retrieval-Augmented Generation (Weeks 19–21)
- RAG architecture and when to use RAG vs prompting vs fine-tuning.
- Ingestion pipelines: parsing, normalization, chunking, embeddings and indexing.
- Runtime query transformation, retrieval, context assembly and grounded generation.
- Citations, source references, metadata and document versioning.
- Hybrid retrieval, reranking, query expansion, multi-query and parent-child retrieval.
- Contextual retrieval, agentic RAG and GraphRAG concepts.
- Access-controlled retrieval, tenant isolation and document permissions.
- Evaluation: retrieval precision/recall, faithfulness, answer relevance and failure analysis.
- **Deliverable:** Engineering knowledge assistant that answers from documents with citations and access controls.

## Stage 4 — Agentic AI (Weeks 22–27)

### Module 8 — AI agents and agentic systems (Weeks 22–25)
- Assistant vs workflow vs agent; agent loop and system boundaries.
- Reasoning-and-acting patterns, ReAct, planning and task decomposition.
- Tool selection, argument validation, tool execution and observation.
- State, short-term memory, long-term memory and context engineering.
- Sequential, parallel and conditional workflows; state machines.
- Human-in-the-loop, approval gates, termination and loop prevention.
- Single-agent and multi-agent patterns: supervisor/worker and handoffs.
- Frameworks: plain Python first, then LangGraph, OpenAI Agents SDK and LlamaIndex workflows.
- Agent testing, trajectory evaluation and failure recovery.
- **Deliverable:** Engineering troubleshooting agent using read-only tools and requiring approval for sensitive actions.

### Module 9 — Model Context Protocol (MCP) and integrations (Weeks 26–27)
- MCP motivation, architecture, host/client/server and JSON-RPC foundations.
- Lifecycle, transports, stdio and Streamable HTTP.
- Tools, resources, prompts, schemas and discovery.
- Python MCP server and client implementation.
- Authentication, authorization, sessions, error handling and security boundaries.
- Remote deployment, testing, debugging and agent integration.
- **Deliverable:** MCP server exposing controlled document search, service health, logs and read-only diagnostic tools.

## Stage 5 — Production AI Engineering (Weeks 28–32)

### Module 10 — Production, evaluation, security and operations (Weeks 28–32)
- Service architecture, API gateways, queues, background workers and async jobs.
- Docker, CI/CD, cloud deployment and Kubernetes fundamentals.
- Model serving, inference patterns, throughput, latency and autoscaling concepts.
- Golden datasets, offline/online evaluation, human review and LLM-as-judge limitations.
- Prompt, RAG and agent regression testing; A/B experiments.
- Logging, tracing, token/cost metrics, OpenTelemetry and LLM observability.
- Caching, batching, quantization, routing, model selection and cost optimization.
- Prompt injection, indirect injection, data leakage, tool abuse and excessive agency.
- Authentication, authorization, secrets, PII handling, audit trails and human approval.
- **Deliverable:** Deploy and operate the RAG/agent application with evaluation, tracing, access controls and failure handling.

## Stage 6 — Advanced engineering and capstone (Weeks 33–36)

### Module 11 — Advanced patterns and capstone (Weeks 33–36)
- Fine-tuning vs RAG vs prompting; LoRA/QLoRA and PEFT concepts.
- Dataset preparation, synthetic data and evaluation-driven development.
- Multimodal fundamentals: vision-language, speech-to-text and text-to-speech.
- Model routing, small language models and advanced agent orchestration.
- Long-running workflows, persistence, recovery and reliability.
- AI system design: quality, security, cost, latency, scalability and maintainability.
- **Capstone:** Enterprise AI engineering platform combining RAG, MCP tools, agent workflow, authorization, evaluation, observability and deployment.
- **Deliverable:** Source code, architecture diagrams, API docs, evaluation report, deployment guide and technical design document.

# Portfolio projects

| Project | Target milestone |
|---|---:|
| P1. ML prediction service | Week 7 |
| P2. Mini Transformer / GPT exploration | Week 10 |
| P3. LLM application API | Week 15 |
| P4. Semantic search engine | Week 18 |
| P5. Enterprise RAG assistant | Week 21 |
| P6. Engineering troubleshooting agent | Week 25 |
| P7. MCP integration server | Week 27 |
| P8. Production AI platform capstone | Week 36 |

## Domain project thread: Distributed Systems Troubleshooting Assistant

Build a realistic engineering assistant that can:
1. Search architecture documents and runbooks.
2. Retrieve historical incidents.
3. Query a mock log-search API and metrics API.
4. Correlate evidence and explain uncertainty.
5. Generate incident reports with source references.
6. Enforce user authorization and use read-only tools by default.
7. Record traces, cost, latency and evaluation outcomes.

The project evolves across the programme rather than being built all at once.

# Core research-paper sequence

Read each paper when its concepts appear. Focus on the problem, motivation, architecture/method, experiments, limitations and engineering implications.

| Topic | Paper | Planned module |
|---|---|---|
| Transformers | [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | 3 |
| Bidirectional language models | [BERT](https://arxiv.org/abs/1810.04805) | 3 |
| Few-shot learning | [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) | 4 |
| Instruction following | [Training Language Models to Follow Instructions with Human Feedback](https://arxiv.org/abs/2203.02155) | 4 |
| RAG | [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401) | 7 |
| Tool use | [Toolformer](https://arxiv.org/abs/2302.04761) | 8 |
| Agent reasoning/action | [ReAct](https://arxiv.org/abs/2210.03629) | 8 |
| Parameter-efficient tuning | [LoRA](https://arxiv.org/abs/2106.09685) | 11 |
| Quantized fine-tuning | [QLoRA](https://arxiv.org/abs/2305.14314) | 11 |
| Long-context limitations | [Lost in the Middle](https://arxiv.org/abs/2307.03172) | 7 |
| RAG evaluation | [RAGAS](https://arxiv.org/abs/2309.15217) | 7 |
| Agent memory | [Generative Agents](https://arxiv.org/abs/2304.03442) | 8 |

# Free reference library

- [3Blue1Brown — Linear Algebra](https://www.3blue1brown.com/topics/linear-algebra)
- [StatQuest](https://www.youtube.com/@statquest)
- [Stanford CS229](https://cs229.stanford.edu/)
- [PyTorch Tutorials](https://pytorch.org/tutorials/)
- [Andrej Karpathy — Neural Networks: Zero to Hero](https://www.youtube.com/@AndrejKarpathy)
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/)
- [Stanford CS25 — Transformers](https://web.stanford.edu/class/cs25/)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/)
- [Microsoft Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
- [LangGraph Documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Qdrant Documentation](https://qdrant.tech/documentation/)
- [OpenAI Developer Documentation](https://platform.openai.com/docs)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

Some platforms have optional paid tiers. We will choose free learning resources and local/open-source implementation paths wherever practical.

# Completion standard

A module is complete only when the learner can:
1. Explain the key concepts without relying on notes.
2. Implement the core idea.
3. Analyze trade-offs and failure cases.
4. Apply it to a realistic engineering problem.
5. Pass a quiz, code review or design discussion.

## Programme caveats
- The plan is a guided sequence, not a rigid calendar. Spend extra time on difficult prerequisites rather than advancing with gaps.
- Frameworks, APIs and model capabilities evolve. Verify current official documentation when implementing.
- No paid certificate is required.
- Use synthetic/public data in portfolio projects; never upload employer secrets or customer data.
