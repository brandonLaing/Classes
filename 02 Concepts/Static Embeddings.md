---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Static Embeddings

Static embeddings assign **one fixed vector per word**, regardless of context. The same word always maps to the same vector no matter where it appears in a sentence.

## Examples

- **[[Word2Vec]]** (Google, 2013) — trained on local context windows
- **[[GloVe]]** (Stanford, 2014) — trained on global co-occurrence statistics

## The context problem

"I went to the **bank** to deposit money." → vector A
"I sat by the river **bank**." → vector A (same!)

Static embeddings cannot distinguish between these uses. The word gets one representation that is a blend of all its meanings across the training corpus.

## Contrast with contextual embeddings

[[Contextual Embeddings]] (used in all modern LLMs) update each token's representation at every [[Attention]] layer, so the final vector reflects the word's meaning *in that specific context*.

| | Static | Contextual |
|---|---|---|
| Examples | Word2Vec, GloVe | All LLM embeddings |
| One vector per word? | Yes | No — changes per context |
| Captures polysemy? | No | Yes |
| Requires full model? | No | Yes |
| Speed | Fast | Slower |

## When static embeddings are still used

- Lightweight applications where full LLM inference is too expensive
- Feature extraction pipelines for traditional ML models
- Semantic similarity in resource-constrained environments

## Related

- [[Embeddings]]
- [[Contextual Embeddings]]
- [[Word2Vec]]
- [[GloVe]]
- [[Attention]]
