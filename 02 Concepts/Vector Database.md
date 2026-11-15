---
tags: [application, architecture]
type: concept
courses: [CS490]
---
# Vector Database

A vector database stores high-dimensional embedding vectors and supports fast approximate nearest-neighbor (ANN) search — retrieving the vectors most similar to a query vector. It is the core storage layer for [[Semantic Search]] in [[Retrieval-Augmented Generation|RAG]] systems.

## Why a specialized database?

Standard relational databases support exact lookup and range queries but cannot efficiently search across billions of vectors for the closest match. Vector databases use specialized index structures (HNSW, IVF, LSH) to make this search tractable.

## Common implementations

| System | Type | Notes |
|---|---|---|
| **FAISS** | Library (Meta) | In-memory; extremely fast; no persistence by default |
| **Pinecone** | Managed cloud service | Fully managed; production-ready |
| **Weaviate** | Open-source + cloud | Supports hybrid search (BM25 + vectors) |
| **Chroma** | Open-source | Popular for local RAG prototyping |
| **Qdrant** | Open-source + cloud | Filtering + vector search |

## Workflow in RAG

```
Documents → chunk → embed → store vectors in vector DB
                                      ↓
Query → embed → ANN search in vector DB → top-k chunks retrieved
```

## Approximate vs. exact search

Exact nearest-neighbor search is O(n) — too slow at scale. ANN algorithms trade a small accuracy loss for dramatic speed gains (milliseconds instead of seconds for billions of vectors).

## Related

- [[Semantic Search]]
- [[Retrieval-Augmented Generation]]
- [[Embeddings]]
- [[Chunking]]
