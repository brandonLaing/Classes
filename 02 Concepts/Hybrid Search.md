---
tags: [application, architecture]
type: concept
courses: [CS490]
---
# Hybrid Search

Hybrid search combines term-based retrieval ([[BM25]]) and embedding-based retrieval ([[Semantic Search]]) to get the benefits of both. Results from both retrievers are merged using **Reciprocal Rank Fusion (RRF)**.

## Motivation

Neither retrieval method is universally best:
- BM25 excels at exact keyword matches (error codes, names, legal terms)
- Semantic search excels at conceptual and paraphrased queries

Hybrid search hedges — a document that ranks well in *either* method is likely relevant.

## Reciprocal Rank Fusion (RRF)

Each document's hybrid score is the sum of its reciprocal rank across all retrievers:

```
RRF_score(doc) = Σ_i  1 / (k + rank_i(doc))
```

- `rank_i(doc)` = the document's rank in retriever i's result list
- `k` = a constant (typically 60) to dampen the impact of very high ranks
- Documents ranked highly by multiple retrievers receive the highest combined scores

## Example

| Document | BM25 rank | Semantic rank | RRF score |
|---|---|---|---|
| Doc A | 1 | 3 | 1/(60+1) + 1/(60+3) ≈ high |
| Doc B | 10 | 1 | 1/(60+10) + 1/(60+1) ≈ high |
| Doc C | 2 | 50 | 1/(60+2) + 1/(60+50) ≈ moderate |

## Trade-offs

- More complex pipeline than single-method retrieval
- May return redundant results if both retrievers return similar candidates
- Slight added latency from running two retrievers in parallel

## Related

- [[BM25]]
- [[Semantic Search]]
- [[Retrieval-Augmented Generation]]
- [[Reranking]]
