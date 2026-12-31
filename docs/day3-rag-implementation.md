# Day 3 — Retrieval-Augmented Generation (RAG)

## Objective

Implement a local RAG pipeline that provides technical
documentation to a multi-agent IT operations orchestrator.

## Architecture

Markdown Runbooks
    -> Document Ingestion
    -> Section-Based Chunking
    -> FastEmbed Embeddings
    -> NumPy Vector Store
    -> Cosine Similarity Search
    -> Research Agent
    -> LangGraph Orchestration

## Technology Stack

- Python
- FastEmbed
- BAAI/bge-small-en-v1.5
- NumPy
- LangGraph
- Amazon Bedrock
- Python unittest
- JSON metadata storage

## Knowledge Base

Five IT troubleshooting runbooks:

- HTTP 503 Service Unavailable
- High CPU Utilization
- Kubernetes CrashLoopBackOff
- CI/CD Pipeline Failure
- Critical CVE Remediation

## Implementation Results

- Documents: 5
- Document chunks: 30
- Embedding dimensions: 384
- Vector matrix shape: (30, 384)
- Metadata records: 30
- Retrieval strategy: Cosine similarity
- Chunking strategy: Markdown sections

## Semantic Retrieval Results

| Incident | Expected Source | Top Similarity |
|---|---|---|
| HTTP 503 | http_503.md | 0.835 |
| Kubernetes restarts | kubernetes_crashloop.md | 0.762 |
| High CPU | high_cpu.md | 0.762 |

- Top-1 source accuracy: 3/3
- Expected-source chunks retrieved: 9/9

Results are based on three preliminary test scenarios.

## Automated Integration Testing

| Test | Result |
|---|---|
| First-attempt approval | Passed |
| Rejection followed by approval | Passed |
| Maximum retry limit | Passed |

Total tests: 3
Execution time: 4.478 seconds

## Cost Optimization

- Local embedding inference
- Local NumPy vector storage
- Mocked LLM responses for automated testing
- No paid AWS inference during these tests
- Existing Amazon Bedrock integration preserved
- Cloud infrastructure deployment disabled

## Security and Reliability

- Source metadata preservation
- Bounded retry mechanism
- Human escalation for unresolved incidents
- Local inference mode enabled by default
- Retrieved documents treated as reference data

## Limitations

Automated tests validate workflow behavior using mocked
LLM responses. Live RAG-grounded LLM reasoning has not
yet been validated against Amazon Bedrock.

The local vector store is designed for a small knowledge
base. A managed vector database could be considered
for production-scale deployments.

## Outcome

Successfully implemented and tested a local RAG pipeline
integrated with a stateful multi-agent IT operations
orchestrator.