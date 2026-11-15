---
tags: [architecture, training]
type: concept
courses: [CS490]
---
# Layer Normalization

Layer normalization (LayerNorm) normalizes the activations across the feature dimension for each token independently. It stabilizes training by preventing activations from becoming too large or too small.

## Formula

For a vector of activations x with dimension D:

```
LayerNorm(x) = γ × (x − μ) / (σ + ε) + β
```

Where:
- μ = mean of x
- σ = standard deviation of x
- γ, β = learned scale and shift parameters
- ε = small constant for numerical stability

## Why it's needed

As a [[Transformer Block]] processes tokens through many layers, activations can shift unpredictably. Without normalization, later layers receive inputs with very different scales than they were initialized to handle, causing training instability.

## Placement in Transformer blocks

Two common conventions:
- **Post-LN** (original Transformer, 2017): LayerNorm after the sublayer + residual
- **Pre-LN** (GPT-2+): LayerNorm before the sublayer — more stable, now standard

```
# Pre-LN (modern):
x = x + MultiHeadAttention( LayerNorm(x) )
x = x + FeedForward( LayerNorm(x) )
```

## Related

- [[Transformer Block]]
- [[Residual Connections]]
- [[Multi-Head Attention]]
- [[Feed-Forward Network]]
