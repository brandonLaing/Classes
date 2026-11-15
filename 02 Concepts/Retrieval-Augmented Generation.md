---
tags: [application, architecture]
type: concept
courses: [CS490]
---
# Retrieval-Augmented Generation (RAG)

RAG is an architecture that combines a retrieval system (search) with a generative LLM. Instead of relying solely on knowledge baked into model weights during training, RAG fetches relevant documents at inference time and feeds them into the model's context.

## Why RAG?

LLMs have a **knowledge cutoff** — they don't know about events after their training data ends. They also sometimes **hallucinate** facts. RAG addresses both problems by grounding the model's response in retrieved documents.

## How it works

```
User query
    ↓
Retriever (vector search / keyword search)
    ↓
Relevant documents fetched from a knowledge base
    ↓
Documents + query passed to LLM as context
    ↓
Grounded, up-to-date response
```

## Components

- **Retriever** — typically uses vector [[Embeddings]] and similarity search (e.g., cosine similarity) to find relevant documents
- **Knowledge base** — a corpus of documents, often chunked and embedded
- **Generator** — the LLM that synthesizes the retrieved content into a response

## Use cases

- Customer support bots with access to internal docs
- Legal or medical QA over large document sets
- Enterprise search and knowledge management
- Any application requiring up-to-date or domain-specific facts

## Retrieval methods

| Method | How | Strengths |
|---|---|---|
| [[BM25]] | Keyword/term frequency | Fast; exact match; no GPU |
| [[Semantic Search]] | Embedding similarity via [[Vector Database]] | Handles synonyms, paraphrasing |
| [[Hybrid Search]] | BM25 + semantic via RRF | Best of both worlds |

## Optimization strategies

- [[Chunking]] — split documents into overlapping segments for precise retrieval
- [[Reranking]] — cross-encoder rescores top candidates for higher precision
- Query rewriting — expand/clarify query before retrieval
- Contextual retrieval — augment chunks with surrounding document context

## When RAG vs. fine-tuning

| | RAG | Fine-Tuning |
|---|---|---|
| Knowledge updates | Easy — just update the index | Expensive — requires retraining |
| Private/recent data | Yes | Yes (but static after training) |
| Reduces hallucination | Strongly | Partially |
| Best for | Dynamic, large knowledge bases | Consistent style/task specialization |

## Related

- [[BM25]]
- [[Semantic Search]]
- [[Hybrid Search]]
- [[Vector Database]]
- [[Chunking]]
- [[Reranking]]
- [[Hallucination]]
- [[AI Agent]]
- [[Foundation Model]]
- [[AI Engineer]]
- [[Embeddings]]
