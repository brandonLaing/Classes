---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Attention Scores

Attention scores are the raw dot-product values that measure how relevant each token is to every other token in a sequence. They are computed in Step 2 of [[Self-Attention]].

## Formula

```
Attention scores = Q × Kᵀ
```

For a sequence of N tokens, this produces an N × N matrix where entry (i, j) measures how much token i should attend to token j.

## Interpretation

- **High score** — the query and key vectors are well-aligned; these tokens are highly relevant to each other
- **Low score** — the tokens share little relevance; less attention will flow between them
- **Masked positions** (in [[Causal Masking|causal models]]) — set to −∞ so Softmax maps them to 0

## Next step

Raw attention scores are scaled and normalized before use:

```
Attention weights = Softmax( (Q × Kᵀ) / √d_k )
```

See: [[Attention Weights]], [[Scaled Dot-Product Attention]]

## Related

- [[Self-Attention]]
- [[Query (Attention)]]
- [[Key (Attention)]]
- [[Attention Weights]]
- [[Softmax]]
- [[Causal Masking]]
