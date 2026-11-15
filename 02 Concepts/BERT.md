---
tags: [model]
type: concept
courses: [CS490]
---
# BERT
**Bidirectional Encoder Representations from Transformers**
*Devlin et al., Google, 2018*

BERT is a landmark [[Masked Language Model]] that learns language representations by predicting masked tokens using *both* left and right context — making it bidirectional.

## How it works

During training, random tokens in a sentence are replaced with `[MASK]`, and the model must predict them using surrounding context:

```
"The [MASK] sat on the mat." → predicted: "cat"
```

## Key characteristics

- **Architecture:** Transformer encoder (not decoder)
- **Training objective:** Masked Language Modeling (MLM) + Next Sentence Prediction (NSP)
- **Bidirectional** — sees full context in both directions
- **Not generative** — cannot produce free-form text

## Common uses

- Sentiment analysis
- Text classification
- Named entity recognition (NER)
- Question answering (when fine-tuned)

## Why it matters

BERT demonstrated that pretraining a deep bidirectional model on unlabeled text and then fine-tuning on specific tasks achieved state-of-the-art results across many NLP benchmarks.

## Related

- [[Masked Language Model]]
- [[Autoregressive Language Model]]
- [[GPT]]
- [[Fine-Tuning]]
- [[Self-Supervised Learning]]
