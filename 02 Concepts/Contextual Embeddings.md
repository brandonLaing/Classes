---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Contextual Embeddings
*Also called: dynamic embeddings*

Contextual embeddings are word/token representations that **change based on surrounding context**. Unlike static embeddings ([[Word2Vec]], [[GloVe]]) which assign one fixed vector per word, contextual embeddings are computed on-the-fly from the full input sequence.

## The context problem with static embeddings

"I went to the **bank** to deposit money."
"I sat by the river **bank**."

Static embeddings give "bank" the same vector in both sentences. Contextual embeddings produce different vectors, capturing that the meaning differs.

## How LLMs produce contextual embeddings

In an LLM, token [[Embeddings]] are initialized from a lookup table, then refined by each [[Attention]] layer. After passing through all transformer layers, each token's vector has been updated to reflect its role in the full context.

```
Input: "bank" in sentence 1
Layer 0 (lookup): [0.2, 0.5, -0.1, ...]   ← same starting vector
Layer 1 (attention): [0.8, 0.1, 0.3, ...]  ← updated by context
...
Layer N: [1.2, -0.4, 0.7, ...]             ← fully contextual
```

## Applications

- **Semantic search** — encode queries and documents; find nearest vectors
- **[[Retrieval-Augmented Generation]]** — embed text chunks for retrieval
- **Classification** — use the `[CLS]` token embedding as sentence representation (BERT)

## Related

- [[Embeddings]]
- [[Word2Vec]]
- [[GloVe]]
- [[Attention]]
- [[Retrieval-Augmented Generation]]
