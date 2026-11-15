---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Scaled Dot-Product Attention

Scaled dot-product attention is the core mathematical operation underlying [[Self-Attention]] in [[Transformer]] models. It takes Queries, Keys, and Values and returns a context-aware output.

## Formula

```
Attention(Q, K, V) = Softmax( QKᵀ / √d_k ) × V
```

## Why "scaled"?

The dot product Q × Kᵀ can produce very large values when **d_k** (the key dimension) is large. Large values push [[Softmax]] into saturation regions where gradients become very small, making training unstable. Dividing by **√d_k** keeps the scores in a stable range.

## Step-by-step

| Step | Operation | Purpose |
|---|---|---|
| 1 | Q × Kᵀ | Compute raw [[Attention Scores]] |
| 2 | ÷ √d_k | Scale to prevent gradient vanishing |
| 3 | Softmax(…) | Normalize into [[Attention Weights]] (sum to 1) |
| 4 | × V | Weighted combination of [[Value (Attention)\|Value]] vectors |

## Related

- [[Self-Attention]]
- [[Query (Attention)]]
- [[Key (Attention)]]
- [[Value (Attention)]]
- [[Attention Scores]]
- [[Attention Weights]]
- [[Softmax]]
- [[Multi-Head Attention]]
