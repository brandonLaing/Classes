---
tags: [training, fundamentals]
type: concept
courses: [CS490]
---
# Self-Supervised Learning

Self-supervised learning is a training approach where the model generates its own supervision signal from unlabeled input data — no human annotation required.

## Why it matters for LLMs

[[Supervised Learning]] requires expensive human-labeled data. Self-supervised learning lets models train on raw text at massive [[Scale]], which is what makes LLMs possible.

## How it works for language models

The most common form is **[[Next-Token Prediction]]**: given a sequence of tokens, predict what comes next. The "label" is simply the next word in the existing text.

**Example:** From the sentence *"I love street food"*, 6 training samples are generated automatically:

| Input (context) | Output (label) |
|---|---|
| `<BOS>` | I |
| `<BOS>`, I | love |
| `<BOS>`, I, love | street |
| `<BOS>`, I, love, street | food |
| `<BOS>`, I, love, street, food | . |
| `<BOS>`, I, love, street, food, . | `<EOS>` |

Every sentence on the internet becomes free training data.

## Other forms

- **Masked language modeling** — used by [[BERT]]; mask tokens and predict them
- **Contrastive learning** — used in vision models like CLIP

## Related

- [[Supervised Learning]]
- [[Next-Token Prediction]]
- [[Language Model]]
- [[Scale]]
- [[Foundation Model]]
