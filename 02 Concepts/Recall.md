---
tags: [fundamentals, application]
type: concept
courses: [CS490]
---
# Recall

Recall (also called **sensitivity** or **true positive rate**) measures the fraction of **actual positives that the model correctly identified**. It answers: "of all the real positives, how many did the model catch?"

## Formula

```
Recall = True Positives / (True Positives + False Negatives)
```

## Intuition

- High recall → model catches most of the positive cases; few slip through
- Low recall → model misses many positives (false negatives)

## When to prioritize recall

Use recall when **false negatives are costly**: disease screening (missing sick patients), fraud detection (missing a fraud), safety systems (missing a hazard).

## Contrast with precision

| Metric | Answers | Penalizes |
|---|---|---|
| [[Precision]] | "How accurate are positive predictions?" | False positives |
| Recall | "How many positives were found?" | False negatives |

There is typically a precision-recall trade-off: lowering the classification threshold increases recall but decreases precision.

## Related

- [[Precision]]
- [[F1 Score]]
- [[Confusion Matrix]]
- [[Class Imbalance]]
- [[Classification Fine-Tuning]]
