---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Positional Embeddings

Positional embeddings encode the **position** of each token in a sequence and are added to the token [[Embeddings]] before the model processes them. They are necessary because [[Attention]] is inherently **order-agnostic** — without positional information, the model would treat "The dog bit the man" and "The man bit the dog" identically.

## Why attention needs positional info

Self-attention computes relationships between all token pairs simultaneously. There is no inherent notion of "first" or "last" — position must be explicitly injected.

## How it works

```
Final input representation = Token Embedding + Positional Embedding
```

Both are vectors of the same dimension **D**, added element-wise.

## Absolute vs. Relative

| Type | Description | Used in |
|---|---|---|
| **Absolute** | Each position (0, 1, 2, …) gets a fixed or learned vector | GPT-2, original Transformer |
| **Relative** | Encodes distance between tokens rather than absolute index | Some newer models; better at generalizing to longer sequences |

## Sinusoidal vs. Learned

- **Sinusoidal** (original Transformer, Vaswani 2017): computed with sine/cosine functions; deterministic, no training required
- **Learned** (GPT-2+): positional embeddings are parameters trained via backpropagation, like token embeddings

## Related

- [[Embeddings]]
- [[Attention]]
- [[Token]]
- [[Large Language Model]]
