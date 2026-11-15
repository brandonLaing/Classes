---
type: concept
courses: [CS461, CS470, CS490]
aliases: ["IR", "Procedural Information Retrieval"]
tags: [ai, retrieval]
---
# Information Retrieval

**In one sentence:** Finding the stored items most relevant to a query — from exact database lookups to ranked keyword and semantic search.

## Approaches
| Approach | Returns | Where |
|---|---|---|
| Exact match / indexed lookup | Exactly matching records | CS470 — hashing, indexes, SQL |
| Keyword ranking | Ranked documents | [[BM25]], PageRank ([[Ch1 - Catalysts for Change#1.4 Milestones in Information Storage and Retrieval|CS304 Ch1]]) |
| Semantic | Nearest in meaning | [[Semantic Search]], [[Vector Database]] |
| Retrieval + generation | Grounded answer | [[Retrieval-Augmented Generation]] |

Quality is measured with [[Precision]] and [[Recall]].

## From CS461
"Procedural information retrieval" ([[CS461 2026-08-28]]) — retrieval as a *process* an intelligent agent performs, not just a lookup.

## Related
- [[Search & Retrieval]]
