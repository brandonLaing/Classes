---
tags: [architecture, model]
type: concept
courses: [CS490]
---
# Transformer

The Transformer is the neural network architecture underlying virtually all modern LLMs. Introduced by Vaswani et al. in 2017 (*"Attention Is All You Need"*), it replaced RNNs and LSTMs as the dominant sequence modeling approach.

## Core innovation

Before the Transformer, sequence models processed tokens one at a time (RNNs, LSTMs). This made it hard to capture long-range dependencies and impossible to parallelize training. The Transformer's key insight: **replace recurrence entirely with [[Attention]]**.

[[Self-Attention]] lets every token directly attend to every other token in a single step, regardless of distance. This enables:
- Parallel processing of the entire sequence
- Direct modeling of long-range dependencies
- Massive scalability

## Architecture

A Transformer is a stack of identical [[Transformer Block|Transformer blocks]]. Each block contains:

| Component | Role |
|---|---|
| [[Multi-Head Attention]] | Context-aware token representations |
| [[Feed-Forward Network]] | Per-token non-linear transformation |
| [[Residual Connections]] | Stabilize training in deep networks |
| [[Layer Normalization]] | Normalize activations per layer |

Input tokens are first converted to vectors via [[Embeddings]] + [[Positional Embeddings]], then passed through all the blocks in sequence.

## Original encoder-decoder design

The 2017 paper introduced a full encoder-decoder architecture for machine translation:
- **Encoder** — bidirectional; reads the full input sequence
- **Decoder** — autoregressive; generates output one token at a time with [[Causal Masking]]

Modern LLMs typically use only one half:
- **Encoder-only** — BERT; bidirectional attention; good for classification/understanding
- **Decoder-only** — GPT family; causal attention; good for generation

## Why it works at scale

The Transformer scales predictably with data and compute — larger models trained on more tokens consistently produce better results. This is the foundation of the [[Scale|scaling laws]] that drove the LLM revolution post-2020.

## Key paper

Vaswani et al. (2017), [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762)

## Related

- [[Transformer Block]]
- [[Self-Attention]]
- [[Multi-Head Attention]]
- [[Attention]]
- [[Positional Embeddings]]
- [[Causal Masking]]
- [[GPT]]
- [[BERT]]
- [[Scale]]
