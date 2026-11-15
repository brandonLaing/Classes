---
tags: [architecture]
type: concept
courses: [CS490]
---
# Transformer Block

A Transformer block is the repeating unit that makes up a [[Transformer]] (and by extension, GPT-style LLMs). Each block takes token representations as input, enriches them with context, and passes them to the next block.

## Components

| Component | Role |
|---|---|
| [[Multi-Head Attention]] | Computes context-aware representations using [[Self-Attention]] |
| [[Feed-Forward Network]] | Applies a non-linear transformation to each token independently |
| [[Residual Connections]] | Adds the block's input directly to its output: `output = x + sublayer(x)` |
| [[Layer Normalization]] | Normalizes activations to stabilize training |

## Structure

```
Input
  ↓
[LayerNorm]
  ↓
[Multi-Head Attention]
  ↓ + residual
[LayerNorm]
  ↓
[Feed-Forward Network]
  ↓ + residual
Output
```

(Exact order of LayerNorm relative to sublayer varies by implementation — "Pre-LN" vs. "Post-LN".)

## Stacking blocks

A complete LLM stacks many identical Transformer blocks. GPT-2 uses 12–48 blocks; GPT-3 uses 96. Each layer refines the representations produced by the previous one, with early layers handling local/syntactic patterns and later layers capturing higher-level semantics.

## Related

- [[Multi-Head Attention]]
- [[Self-Attention]]
- [[Feed-Forward Network]]
- [[Residual Connections]]
- [[Layer Normalization]]
- [[Transformer]]
