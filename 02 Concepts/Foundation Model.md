---
tags: [model, fundamentals]
type: concept
courses: [CS490]
---
# Foundation Model

A foundation model is a large model pretrained on broad, diverse data that can be adapted (fine-tuned or prompted) for many different downstream tasks. The term was coined by Bommasani et al. (2021) at Stanford.

## Key properties

- **Pretrained once** on massive data at great expense (~millions of dollars)
- **General-purpose** — not designed for one task; adaptable to many
- **Fine-tunable** — can be specialized cheaply via [[Fine-Tuning]]
- **Promptable** — can perform new tasks zero/few-shot without retraining

## Why they matter

Before foundation models, every task required training a separate model from scratch. Foundation models shift the paradigm: train once, deploy many times.

## Examples

| Model | Organization | Modality |
|---|---|---|
| [[GPT-4]] | OpenAI | Text, image |
| Claude | Anthropic | Text |
| Llama | Meta | Text |
| [[BERT]] | Google | Text |
| DALL·E | OpenAI | Image |
| Whisper | OpenAI | Audio |

## The AI Engineering workflow

```
Large dataset → Pretraining → Foundation Model → Fine-tuning / Prompting → Application
```

AI Engineers typically start from a foundation model rather than training from scratch. See [[AI Engineer]].

## Further reading

- Bommasani et al. (2021), [*On the Opportunities and Risks of Foundation Models*](https://arxiv.org/abs/2108.07258)

## Related

- [[Fine-Tuning]]
- [[Scale]]
- [[Self-Supervised Learning]]
- [[AI Engineer]]
- [[GPT]]
