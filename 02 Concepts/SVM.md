---
tags: [traditional-ml, model]
type: concept
courses: [CS490]
---
# SVM
**Support Vector Machine**

An SVM is a classical [[Supervised Learning]] algorithm that finds the optimal decision boundary (hyperplane) separating classes in a dataset.

## How it works

SVMs try to find the hyperplane that maximizes the **margin** — the distance between the boundary and the nearest data points from each class (called support vectors).

## For text classification

SVMs work well on text when combined with good [[Feature Engineering]] (e.g., TF-IDF vectors). They were state-of-the-art for many NLP tasks before deep learning.

## Limitations compared to LLMs

| Feature | SVM | LLM |
|---|---|---|
| Requires labeled data | Yes | No (pretraining) |
| Feature engineering | Manual | Automatic |
| Context understanding | Limited (bag-of-words) | Long-range [[Attention]] |
| Transferability | Weak | Strong (zero/few-shot) |

## Related

- [[Supervised Learning]]
- [[Feature Engineering]]
- [[Naive Bayes]]
- [[Bag-of-Words]]
