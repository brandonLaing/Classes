---
tags: [training, architecture]
type: concept
courses: [CS490]
---
# LoRA

LoRA (Low-Rank Adaptation) is a [[PEFT|parameter-efficient fine-tuning]] method that adapts a pretrained LLM by injecting small trainable low-rank matrices alongside frozen base weights. Proposed by Hu et al. (2021).

## The problem it solves

[[Fine-Tuning|Full fine-tuning]] updates every weight in the model — for a 175B parameter model like [[GPT-3]], this requires terabytes of optimizer state. LoRA reduces trainable parameters by 100–10,000× while achieving comparable performance.

## Core mechanism

For a target weight matrix W ∈ ℝ^(d×k), LoRA learns a low-rank factorized update:

```
ΔW ≈ A × B

A ∈ ℝ^(d×r)   (initialized randomly)
B ∈ ℝ^(r×k)   (initialized to zero)
r ≪ d, k       (rank hyperparameter)
```

The effective weight at inference:
```
W_new = W_original + (α/r) × A × B
```

B initialized to zero ensures the model starts identical to the pretrained base.

## Parameter savings

For d = k = 1024, r = 8:
- Full update: 1,048,576 parameters
- LoRA: 16,384 parameters → **64× reduction**

## What trains vs. what freezes

```
W (base weights)  → FROZEN
A, B (adapters)   → TRAINED
```

Only the adapters receive gradients and optimizer state.

## Where it's inserted

Typically the Q, K, V projections in [[Multi-Head Attention]]; optionally the output projection and [[Feed-Forward Network]] linear layers.

## Key hyperparameters

| Param | Role |
|---|---|
| **r (rank)** | Adapter capacity; typically 8–16 |
| **α (alpha)** | Scaling factor; controls update magnitude via α/r |
| **Target modules** | Which layers receive adapters |

## Deployment: merge or keep separate

After training, adapters can be **merged** into base weights (`W + A×B`) for zero-overhead inference, or kept separate to swap adapters at runtime.

## Variants

- [[QLoRA]] — LoRA on a 4-bit quantized base model; fine-tune huge models on one GPU
- **AdaLoRA** — adaptive rank allocation across layers
- **rsLoRA** — rank-stabilized scaling (α/√r)
- **DoRA** — decomposes weight into magnitude + direction

## Related

- [[PEFT]]
- [[QLoRA]]
- [[Fine-Tuning]]
- [[Layer Freezing]]
- [[Multi-Head Attention]]
- [[Low-Rank Decomposition]]
