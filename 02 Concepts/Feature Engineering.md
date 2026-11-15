---
tags: [traditional-ml]
type: concept
courses: [CS490]
---
# Feature Engineering

Feature engineering is the process of manually selecting, transforming, or creating input variables (features) to improve a machine learning model's performance.

## In traditional ML

Classical models like [[SVM|SVMs]] and [[Naive Bayes]] cannot learn representations from raw data — a human must decide what the model should "see." For text tasks this often means:

- **Bag-of-words vectors** — word count representations
- **TF-IDF scores** — word importance weighting
- **N-grams** — sequences of N words
- **Hand-crafted linguistic features** — POS tags, sentence length, etc.

This is time-consuming and requires domain expertise. It also means the features are limited to what humans think to include.

## In LLMs

LLMs eliminate manual feature engineering entirely. Through [[Self-Supervised Learning]] on raw text, they automatically learn rich internal representations ([[Embeddings]]) that capture meaning, syntax, and context far better than hand-crafted features.

## Why this matters

The shift from manual feature engineering to learned representations is one of the key reasons LLMs outperform traditional ML on language tasks.

## Related

- [[Supervised Learning]]
- [[Self-Supervised Learning]]
- [[SVM]]
- [[Naive Bayes]]
- [[Language Model]]
