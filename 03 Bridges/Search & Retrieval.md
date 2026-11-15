---
type: bridge
courses: [CS470, CS490, CS461]
---
# Search & Retrieval

> **The shared idea:** given a question, find the most relevant stored items quickly — by exact match (databases), by keyword score, or by meaning (embeddings).

| Class | Style of retrieval | Notes |
|---|---|---|
| CS470 | Exact / range lookup via hashing, sorted files, indexes; query optimization | [[Ch16 - Disk Storage, Basic File Structures, and Hashing]] · [[Ch18 - Algorithms for Query Processing and Optimization]] |
| CS490 | Keyword ([[BM25]]), meaning ([[Semantic Search]], [[Embeddings]]), both ([[Hybrid Search]]); [[Vector Database]]; [[Retrieval-Augmented Generation]] | [[9. RAG & Agents]] |
| CS461 | "Procedural information retrieval" | [[CS461 2026-08-28]] |

## Same idea
- A [[Vector Database]] is still a database: it needs an index so it doesn't scan everything — the same motivation as CS470 hashing.
- [[Chunking]] documents for RAG ≈ choosing record/block size in CS470.
- [[Reranking]] ≈ a two-stage query plan: cheap filter first, expensive scoring second.

## Where they differ
- SQL returns *exactly* the matching rows; semantic search returns the *nearest* ones, ranked.
- DB correctness is binary; retrieval quality is measured with [[Precision]] and [[Recall]].

## Open questions
- How do approximate nearest-neighbor indexes compare to B-trees and hashing?

## Concept notes
[[Information Retrieval]] · [[Keys (Relational Model)]] · [[BM25]] · [[Semantic Search]] · [[Vector Database]]
