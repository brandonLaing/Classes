---
tags: [training, traditional-ml]
type: concept
courses: [CS490]
---
# Supervised Learning

Supervised learning is a machine learning approach where a model is trained on labeled data — each input example is paired with a known correct output (label).

## How it works

1. Collect a dataset of (input, label) pairs
2. Train the model to map inputs to the correct labels
3. Evaluate on held-out labeled data

## Examples

| Task | Input | Label |
|---|---|---|
| Spam detection | Email text | "Spam" / "Not Spam" |
| Sentiment analysis | Review text | "Positive" / "Negative" |
| Image classification | Photo | "Cat" / "Dog" |

## Limitation for LLMs

Labeling data is **expensive and time-consuming**. At the scale LLMs require (billions of examples), supervised learning is impractical. This is why LLMs use [[Self-Supervised Learning]] for pretraining instead.

Supervised learning *is* still used in [[Fine-Tuning]] — specifically [[Classification Fine-Tuning]] and [[Instruction Fine-Tuning]] — after a model has been pretrained.

## Contrast with

- [[Self-Supervised Learning]] — model generates its own labels from raw data
- Unsupervised learning — no labels at all; finds structure in data

## Related

- [[Self-Supervised Learning]]
- [[Fine-Tuning]]
- [[Classification Fine-Tuning]]
