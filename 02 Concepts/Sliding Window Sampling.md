---
tags: [training, fundamentals]
type: concept
courses: [CS490]
---
# Sliding Window Sampling
*Also called: data sampling with a sliding window*

Sliding window sampling is the method used to create **self-supervised training pairs** from a long text corpus for training autoregressive LLMs.

## How it works

For each position in the text, the model is given an **input chunk** (context) and must predict the **target** — the same chunk shifted one position to the right.

```
Text: "I love street food"

Context x:   [I, love, street, food]
Target y:    [love, street, food, <EOS>]
```

Every token's prediction becomes a training example. This generates a huge number of examples from raw text at no annotation cost ([[Self-Supervised Learning]]).

## Stride

The **stride** controls how much the window moves after each sample:

- **Stride = 1** — maximum overlap; windows shift by one token at a time. Creates the most training examples but adjacent samples are highly redundant
- **Stride = context length** — no overlap; each sample is completely independent

## Context length (max sequence length)

The window size is bounded by the model's **context length** — the maximum number of tokens it can process at once. Longer context = more information per sample but exponentially more computation in [[Attention]].

## Related

- [[Self-Supervised Learning]]
- [[Next-Token Prediction]]
- [[Token]]
- [[Autoregressive Language Model]]
- [[Attention]]
