---
tags: [application, architecture]
type: concept
courses: [CS490]
---
# Reranking

Reranking is a post-retrieval step where a more powerful model re-scores the initial candidate set and selects the most relevant results. It improves retrieval precision by compensating for the approximate nature of fast first-stage retrievers.

## Two-stage retrieval pipeline

```
Stage 1 (fast): BM25 or semantic search → top-50 candidates (approximate)
Stage 2 (accurate): cross-encoder reranker → top-5 results (precise)
```

## Bi-encoder vs. cross-encoder

| | Bi-encoder (first stage) | Cross-encoder (reranker) |
|---|---|---|
| Input | Encodes query and doc separately | Encodes query + doc together |
| Speed | Fast — doc vectors pre-computed | Slow — must run per (query, doc) pair |
| Accuracy | Approximate | More accurate |
| Usage | Retrieve candidate set | Rerank the candidate set |

A cross-encoder sees the full (query, document) pair at once, allowing it to model fine-grained interactions that a bi-encoder misses. This makes it more accurate but too slow for full-corpus retrieval.

## When to use

Reranking is justified when:
- Retrieval precision is critical (e.g., medical QA, legal research)
- First-stage retrieval returns many plausible but imprecise results
- Latency budget allows for the extra inference step

## Related

- [[Retrieval-Augmented Generation]]
- [[Semantic Search]]
- [[BM25]]
- [[Hybrid Search]]
- [[Chunking]]
