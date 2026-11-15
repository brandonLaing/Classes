---
tags: [fundamentals, application]
type: concept
courses: [CS490]
---
# Precision

Precision is a classification evaluation metric that measures the fraction of **positive predictions that were actually correct**. It answers: "of everything the model labeled as positive, how many really were?"

## Formula

```
Precision = True Positives / (True Positives + False Positives)
```

## Intuition

- High precision → when the model says "spam," it's almost always right
- Low precision → model triggers too many false alarms

## When to prioritize precision

Use precision when **false positives are costly**: spam filters (blocking legitimate emails), fraud detection (freezing valid transactions), medical screening (unnecessary treatment).

## Contrast with recall

| Metric | Answers | Penalizes |
|---|---|---|
| Precision | "How accurate are positive predictions?" | False positives |
| [[Recall]] | "How many positives were found?" | False negatives |

There is typically a precision-recall trade-off: raising the classification threshold increases precision but decreases recall.

## Related

- [[Recall]]
- [[F1 Score]]
- [[Confusion Matrix]]
- [[Class Imbalance]]
- [[Classification Fine-Tuning]]
