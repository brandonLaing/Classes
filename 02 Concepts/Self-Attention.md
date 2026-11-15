---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Self-Attention

Self-attention is the mechanism that allows each token in a sequence to look at all other tokens in the same sequence and update its representation based on their relevance.

## Core idea

Before self-attention, each token has a fixed embedding — the word "bank" always has the same vector regardless of context. After self-attention, each token's vector is updated to incorporate information from the tokens that are most relevant to it. "Bank" in a financial context and "bank" in a geographic context end up with different representations.

## How it works

For each token in the sequence:
1. Compute [[Query (Attention)|Query]], [[Key (Attention)|Key]], and [[Value (Attention)|Value]] vectors via learned projections
2. Score the query against all keys to get [[Attention Scores]]
3. Scale and apply [[Softmax]] to get [[Attention Weights]]
4. Compute a weighted sum of all value vectors

The result is a new, context-aware representation for every token.

## Full formula

```
Attention(Q, K, V) = Softmax( QKᵀ / √d_k ) × V
```

See: [[Scaled Dot-Product Attention]]

## Why it matters

Self-attention is what separates modern [[Transformer]] models from earlier RNN/LSTM architectures. RNNs processed tokens sequentially; self-attention processes all tokens in parallel and can capture relationships across any distance in the sequence.

## Related

- [[Attention]]
- [[Query (Attention)]]
- [[Key (Attention)]]
- [[Value (Attention)]]
- [[Attention Scores]]
- [[Attention Weights]]
- [[Causal Masking]]
- [[Multi-Head Attention]]
- [[Transformer Block]]
