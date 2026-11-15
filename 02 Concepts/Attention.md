---
tags: [architecture, fundamentals]
type: concept
courses: [CS490]
---
# Attention

Attention is the mechanism at the core of Transformer-based models (including all modern LLMs). It allows a model to weigh the relevance of every token in a sequence when processing any given token — enabling **long-range context understanding**.

## The core idea

When processing a token, instead of treating all other tokens equally, attention assigns a **score** to each other token reflecting how relevant it is. The model then takes a weighted sum of all token representations.

Example: In *"The animal didn't cross the street because it was too tired"*, when processing *"it"*, attention allows the model to strongly attend to *"animal"* — resolving the coreference.

## Self-attention

In **self-attention**, every token attends to every other token in the same sequence. This is what gives Transformers their power — they capture dependencies regardless of distance in the sequence.

## Multi-head attention

Modern models use **multi-head attention**: multiple attention mechanisms run in parallel, each learning to attend to different types of relationships (syntactic, semantic, positional, etc.).

## Why it replaced RNNs

Earlier models (RNNs, LSTMs) processed sequences step by step and struggled with long-range dependencies. Attention processes the entire sequence simultaneously and handles long-range context directly.

## Further reading

- Lilian Weng, ["Attention? Attention!"](https://lilianweng.github.io/posts/2018-06-24-attention/) — accessible blog post
- Vaswani et al. (2017), *"Attention Is All You Need"* — original Transformer paper

## Related

- [[Self-Attention]]
- [[Multi-Head Attention]]
- [[Scaled Dot-Product Attention]]
- [[Attention Scores]]
- [[Attention Weights]]
- [[Causal Masking]]
- [[Contextual Embeddings]]
- [[Transformer Block]]
- [[Language Model]]
- [[BERT]]
- [[GPT]]
- [[Bag-of-Words]]
