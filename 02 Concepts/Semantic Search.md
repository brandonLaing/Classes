---
tags: [application, architecture]
type: concept
courses: [CS490]
---
# Semantic Search

Semantic search (embedding-based retrieval) retrieves documents by comparing the *meaning* of a query against pre-indexed document [[Embeddings]] using vector similarity. Unlike [[BM25]], it captures semantic relationships rather than just keyword overlap.

## How it works

1. **Index time:** embed all documents → store vectors in a [[Vector Database]]
2. **Query time:** embed the query → find documents whose vectors are closest to the query vector

```
similarity(query, doc) = cosine_similarity(embed(query), embed(doc))
```

Cosine similarity measures the angle between vectors — vectors pointing in similar directions represent semantically similar content.

## Vector search

Finding the nearest neighbors in a high-dimensional embedding space is done efficiently with approximate nearest-neighbor (ANN) algorithms (e.g., HNSW, IVF in FAISS, Pinecone, Weaviate).

## Strengths

- Captures semantic meaning — handles synonyms, paraphrasing, conceptual relationships
- "What causes prices to rise?" matches "inflation factors" even with zero word overlap
- Strong for conversational and open-ended queries

## Weaknesses

- Depends heavily on embedding model quality
- Can obscure exact matches — "error code E-404" might retrieve semantically similar but wrong results
- Computationally heavier than [[BM25]]; requires GPU for embedding at scale

## Evaluation metrics

- **Context precision** — of the retrieved chunks, what fraction are actually relevant?
- **Context recall** — of all relevant chunks, what fraction were retrieved?

## In RAG

Semantic search is the primary retrieval method in most [[Retrieval-Augmented Generation|RAG]] pipelines. Often combined with [[BM25]] in [[Hybrid Search]] for better coverage.

## Related

- [[Retrieval-Augmented Generation]]
- [[BM25]]
- [[Hybrid Search]]
- [[Vector Database]]
- [[Embeddings]]
- [[Reranking]]
