---
tags: [architecture, fundamentals]
type: concept
courses: [CS490]
---
# GELU

GELU (Gaussian Error Linear Unit) is the activation function used in [[GPT-2]], [[GPT-3]], BERT, and most modern [[Transformer]] models. It replaced ReLU in LLM architectures.

## Formula

```
GELU(x) = x × Φ(x)
```

Where **Φ(x)** is the cumulative distribution function (CDF) of a standard Gaussian distribution. In practice, a fast approximation is used:

```
GELU(x) ≈ 0.5 × x × (1 + tanh(√(2/π) × (x + 0.044715 × x³)))
```

## Why GELU over ReLU

| | ReLU | GELU |
|---|---|---|
| Negative inputs | Hard zero (dead neurons) | Small non-zero contribution |
| Transition at zero | Sharp / discontinuous | Smooth curve |
| Gradient at zero | Undefined / 0 | Smooth, non-zero |
| Dead neuron problem | Yes | No |
| Used in | Older architectures | GPT-2+, BERT, most LLMs |

**Dead neurons:** ReLU outputs exactly 0 for all negative inputs. If a neuron's pre-activation is always negative, its gradient is always 0 — the neuron never updates (it's "dead"). GELU avoids this by allowing small non-zero outputs for slightly negative inputs.

## In the Transformer FeedForward block

```
Linear(768 → 3072) → GELU → Linear(3072 → 768)
```

GELU sits between the two linear layers in the [[Feed-Forward Network]] inside each [[Transformer Block]].

## Related

- [[Feed-Forward Network]]
- [[Transformer Block]]
- [[GPT-2]]
