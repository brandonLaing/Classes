---
tags: [architecture]
type: concept
courses: [CS490]
---
# Feed-Forward Network

The feed-forward network (FFN) is one of the four components in a [[Transformer Block]]. It applies a non-linear transformation to each token's representation **independently** (no information crosses between tokens at this step).

## Structure

A standard FFN in a Transformer has two linear layers with a non-linear activation in between:

```
FFN(x) = activation( x × W₁ + b₁ ) × W₂ + b₂
```

The hidden dimension is typically 4× the model dimension (e.g., model dim 768 → FFN hidden dim 3072 in GPT-2).

## Role in the Transformer block

While [[Multi-Head Attention]] handles token-to-token communication (relationships across the sequence), the FFN processes each token's representation in isolation — applying a learned non-linear transformation that the attention mechanism alone cannot express.

Conceptually: attention mixes information across tokens; FFN processes each token's mixed representation to produce the final output for that layer.

## Related

- [[Transformer Block]]
- [[Multi-Head Attention]]
- [[Residual Connections]]
- [[Layer Normalization]]
