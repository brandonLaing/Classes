---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Attention Weights

Attention weights are the normalized probabilities produced by applying [[Softmax]] to the scaled [[Attention Scores]]. They determine how much each token contributes to another token's output representation.

## Formula

```
Attention weights = Softmax( (Q × Kᵀ) / √d_k )
```

## Properties

- Each row sums to 1 (they are a probability distribution over tokens)
- Higher weight → that token contributes more to the output
- Lower weight → that token contributes less
- In [[Causal Masking|causal attention]], weights for future positions are 0

## How they're used

The attention weights are multiplied by the [[Value (Attention)|Value]] vectors and summed to produce the output:

```
Output = Attention weights × V
```

This is a **soft weighted average** — every token in the sequence contributes to the output, but tokens with higher weights contribute more. This is in contrast to hard attention, which would select exactly one token.

## Related

- [[Self-Attention]]
- [[Attention Scores]]
- [[Softmax]]
- [[Value (Attention)]]
- [[Scaled Dot-Product Attention]]
