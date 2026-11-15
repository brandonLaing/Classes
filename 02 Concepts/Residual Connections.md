---
tags: [architecture, training]
type: concept
courses: [CS490]
---
# Residual Connections

Residual connections (also called **skip connections**) add a layer's input directly to its output, bypassing the layer's transformation:

```
output = x + sublayer(x)
```

## Why they matter

Without residual connections, stacking many layers causes the **vanishing gradient problem** — gradients become too small to update early layers during backpropagation. Residuals provide a direct gradient path back through the network, enabling training of very deep models.

They also give the network an easy way to "do nothing" if needed: if the sublayer produces 0, the output is just the input unchanged. This makes initialization easier and training more stable.

## In Transformers

Every [[Transformer Block]] applies residual connections around both the [[Multi-Head Attention]] sublayer and the [[Feed-Forward Network]] sublayer:

```
x = x + MultiHeadAttention(LayerNorm(x))
x = x + FeedForward(LayerNorm(x))
```

## History

Introduced by He et al. (2015) in **ResNet** for image classification. Adopted by the Transformer (Vaswani et al., 2017) and now universal in deep learning architectures.

## Related

- [[Transformer Block]]
- [[Layer Normalization]]
- [[Multi-Head Attention]]
- [[Feed-Forward Network]]
