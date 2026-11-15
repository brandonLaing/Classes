---
tags: [fundamentals, training]
type: concept
courses: [CS490]
---
# Scale

In the context of LLMs, "scale" refers to training models with significantly more parameters and data than previous generations. Post-2020, scale has been the primary driver of AI capability improvements.

## Two dimensions of scale

1. **Parameters** — the number of learnable weights in the model. More parameters = more capacity to learn complex patterns.
2. **Training data** — the number of tokens the model is trained on. More data = broader and more robust language understanding.

## Why scale matters

Scaling produces emergent capabilities — abilities that appear suddenly at certain model sizes and weren't present in smaller versions. Examples include:
- Multi-step reasoning
- Few-shot learning (adapting from examples in the prompt)
- Code generation
- Following complex instructions

## Scaling laws

Research (Kaplan et al., 2020 — "Scaling Laws for Neural Language Models") showed that model performance improves predictably as a power law with more compute, data, and parameters.

## Cost

Scale is expensive. Training [[GPT-3]] cost approximately **$4.6 million** in compute. This is why most practitioners use pretrained [[Foundation Model|foundation models]] rather than training from scratch.

## Related

- [[Foundation Model]]
- [[Self-Supervised Learning]]
- [[GPT]]
- [[Large Language Model]]
