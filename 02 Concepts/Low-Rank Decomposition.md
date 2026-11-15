---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Low-Rank Decomposition

Low-rank decomposition is a mathematical technique that approximates a large matrix as the product of two smaller matrices. It is the mathematical foundation of [[LoRA]].

## The idea

A matrix M ∈ ℝ^(d×k) has rank r if it can be exactly expressed as:

```
M = A × B
where A ∈ ℝ^(d×r), B ∈ ℝ^(r×k)
```

When r ≪ d, k, storing A and B requires far fewer numbers than storing M directly:
- M: d × k values
- A + B: d×r + r×k = r(d + k) values

## Why fine-tuning updates are low rank

Empirically, the weight changes needed to adapt a pretrained model to a new task tend to have low **intrinsic rank** — the meaningful adaptation lives in a low-dimensional subspace of the full weight space. This is the key hypothesis behind [[LoRA]].

## In LoRA

LoRA doesn't decompose the original weight W — it approximates the **update** ΔW:

```
ΔW ≈ A × B   (rank r approximation of the full update)
W_new = W_original + A × B
```

## Parameter savings example

For d = k = 1024:
- Full matrix: 1,048,576 values
- Rank-8 decomposition: 8 × (1024 + 1024) = 16,384 values → **64× smaller**

## Related

- [[LoRA]]
- [[PEFT]]
- [[Fine-Tuning]]
- [[Multi-Head Attention]]
