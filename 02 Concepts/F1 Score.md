---
tags: [fundamentals, application]
type: concept
courses: [CS490]
---
# F1 Score

The F1 score is the **harmonic mean of [[Precision]] and [[Recall]]**. It provides a single metric that balances both concerns, particularly useful when classes are imbalanced.

## Formula

```
F1 = 2 × (Precision × Recall) / (Precision + Recall)
```

## Why harmonic mean?

The harmonic mean punishes extreme imbalance between precision and recall more than the arithmetic mean. A model with precision=1.0 and recall=0.01 gets:
- Arithmetic mean: 0.505 (misleadingly high)
- Harmonic mean (F1): 0.02 (correctly very low)

## Interpretation

| F1 Score | Interpretation |
|---|---|
| 1.0 | Perfect precision and recall |
| 0.5–0.8 | Moderate; room for improvement |
| < 0.5 | Poor; significant misclassification |

## Variants

- **Macro F1** — average F1 across classes, treating each equally (useful for [[Class Imbalance]])
- **Weighted F1** — average F1 weighted by class frequency
- **Micro F1** — compute globally across all instances

## When to use

F1 is the go-to metric when both [[Precision]] and [[Recall]] matter and the dataset has [[Class Imbalance|class imbalance]]. Standard in NLP classification benchmarks.

## Related

- [[Precision]]
- [[Recall]]
- [[Confusion Matrix]]
- [[Class Imbalance]]
- [[Classification Fine-Tuning]]
