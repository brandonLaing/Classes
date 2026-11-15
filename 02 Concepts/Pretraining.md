---
tags: [training, fundamentals]
type: concept
courses: [CS490]
---
# Pretraining

Pretraining is the initial, large-scale training phase where an LLM learns general language understanding from massive amounts of **unlabeled text**. It is the most compute-intensive and expensive step in building an LLM.

## The task

GPT-style models are pretrained using [[Next-Token Prediction]]: given a sequence of tokens, predict the next one. This is a [[Self-Supervised Learning]] task — the labels come from the data itself (the next token in the sequence).

## What the model learns

Despite the simplicity of next-token prediction, pretraining at scale produces **emergent abilities** — capabilities that were never explicitly trained for:
- Classification
- Translation
- Summarization
- Reasoning
- Code generation

These abilities arise because predicting the next token well requires deep understanding of grammar, facts, logic, and context.

## Scale

| Model | Tokens | Cost |
|---|---|---|
| GPT-3 | ~300B | ~$4.6M |
| Llama 2 (7B) | 2T | ~$690K |
| Llama 3 | 16T | — |

## The result: a Foundation Model

After pretraining, the model is a **[[Foundation Model]]** — it can complete text and perform few-shot tasks, but is not yet specialized. [[Fine-Tuning]] then adapts it to specific tasks.

## Related

- [[Self-Supervised Learning]]
- [[Next-Token Prediction]]
- [[Training Loop]]
- [[Cross-Entropy Loss]]
- [[Foundation Model]]
- [[Fine-Tuning]]
- [[Scale]]
