---
tags: [architecture, training]
type: concept
courses: [CS490]
---
# Dropout

Dropout is a regularization technique that randomly sets a fraction of neuron activations to zero during training. It prevents overfitting by forcing the network to learn redundant representations — no single neuron can be relied upon, so the model distributes knowledge across many neurons.

## How it works

During **training:** each activation is independently zeroed out with probability **p** (the dropout rate). The remaining activations are scaled up by 1/(1−p) to preserve the expected value.

During **inference:** dropout is disabled — all neurons are active and no scaling is applied.

```python
# p = dropout rate (e.g., 0.1 means 10% dropped)
dropout = nn.Dropout(p=0.1)

# Training: randomly zeros 10% of values
x = dropout(x)

# Inference: model.eval() → dropout becomes a no-op
```

## In GPT-2

Dropout is applied at several points:
- After the combined token + positional embedding
- After the attention output within each [[Transformer Block]]
- After the [[Feed-Forward Network]] output within each block

GPT-2 uses a dropout rate of **0.1** (10%).

## Why it helps

- Prevents co-adaptation: neurons can't rely on specific other neurons always being active
- Acts like training an ensemble of many subnetworks simultaneously
- Reduces overfitting, especially on smaller datasets

## Related

- [[Transformer Block]]
- [[Layer Normalization]]
- [[Residual Connections]]
- [[GPT-2]]
