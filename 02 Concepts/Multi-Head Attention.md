---
tags: [architecture, fundamentals]
type: concept
courses: [CS490]
---
# Multi-Head Attention

Multi-head attention runs several [[Self-Attention]] operations in parallel, each with its own learned weight matrices. The outputs are concatenated and projected back into the model dimension.

## Motivation

A single attention operation can only capture one type of relationship at a time. Natural language has many simultaneous relationships:

- Pronoun → antecedent ("she" refers to "Amina")
- Subject → verb agreement
- Topic words across long range
- Clause boundaries and punctuation
- Short-range syntactic dependencies

Running H attention heads in parallel lets each head specialize in a different pattern.

## Formula

```
MultiHead(Q, K, V) = Concat(head₁, head₂, …, head_H) × W_o

where: headᵢ = Attention(Q·W_qᵢ, K·W_kᵢ, V·W_vᵢ)
```

Each head has its own weight matrices **W_qᵢ**, **W_kᵢ**, **W_vᵢ** — learned independently during training.

## Steps

1. Project input into H separate Q, K, V triples (one per head)
2. Run [[Scaled Dot-Product Attention]] independently in each head
3. Concatenate all H output vectors
4. Apply a final linear projection W_o back to the model dimension

## Dimensions

If the model dimension is D and there are H heads, each head typically operates on dimension D/H. The concatenated output has dimension H × (D/H) = D — same as the input.

## Related

- [[Self-Attention]]
- [[Scaled Dot-Product Attention]]
- [[Transformer Block]]
- [[Attention Weights]]
