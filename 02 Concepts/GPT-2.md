---
tags: [model, architecture]
type: concept
courses: [CS490]
---
# GPT-2

GPT-2 is OpenAI's second-generation autoregressive language model, released in 2019. It is the reference architecture for understanding modern decoder-only [[Transformer]] models — same design as [[GPT-3]], just smaller.

## Why GPT-2 is studied

- Open-source pretrained weights available (unlike GPT-3/4)
- Clean, well-documented architecture
- Small enough to build from scratch and run locally
- Identical structural pattern to larger GPT models

## GPT-2 Small Specifications

| Component | Value |
|---|---|
| Embedding Dimension | 768 |
| Transformer Blocks (Layers) | 12 |
| Attention Heads | 12 |
| Context Length | 1,024 tokens |
| Vocabulary Size | 50,257 ([[BPE]]) |
| FeedForward Hidden Dim | 3,072 (4 × 768) |
| **Total Parameters** | **~124 million** |

## Architecture summary

```
Input token IDs
  ↓  Token Embedding + Positional Embedding
  ↓  Dropout
  ↓  12 × Transformer Block
       (Masked Multi-Head Attention + FFN + LayerNorm + Residuals)
  ↓  Final Layer Normalization
  ↓  Linear head (768 → 50,257)
Output: Logits [batch, seq_len, vocab_size]
```

## Key design choices

- **Decoder-only** — no encoder; uses [[Causal Masking]] for autoregressive generation
- **Pre-LN** — [[Layer Normalization]] applied *before* each sublayer (more stable than Post-LN)
- **[[GELU]] activation** — used in [[Feed-Forward Network]] instead of ReLU
- **[[BPE]] tokenizer** — 50,257 token vocabulary

## Related

- [[GPT]]
- [[GPT-3]]
- [[Transformer]]
- [[Transformer Block]]
- [[Multi-Head Attention]]
- [[Causal Masking]]
- [[GELU]]
- [[Layer Normalization]]
