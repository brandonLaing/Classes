---
tags: [fundamentals, application]
type: concept
courses: [CS490]
---
# Confusion Matrix

A confusion matrix is a table that summarizes a classifier's predictions against the true labels, broken down by each combination of predicted and actual class. It gives a complete picture of where a model succeeds and fails.

## Binary classification layout

|  | Predicted Positive | Predicted Negative |
|---|---|---|
| **Actual Positive** | True Positive (TP) | False Negative (FN) |
| **Actual Negative** | False Positive (FP) | True Negative (TN) |

## The four cells

| Cell | Meaning | Example (spam) |
|---|---|---|
| **TP** | Correctly identified positive | Spam correctly labeled spam |
| **TN** | Correctly identified negative | Ham correctly labeled ham |
| **FP** | Negative misclassified as positive | Ham incorrectly labeled spam |
| **FN** | Positive misclassified as negative | Spam incorrectly labeled ham |

## Derived metrics

From the confusion matrix you can compute:
- **Accuracy** = (TP + TN) / total
- **[[Precision]]** = TP / (TP + FP)
- **[[Recall]]** = TP / (TP + FN)
- **[[F1 Score]]** = 2 × Precision × Recall / (Precision + Recall)

## Why it's useful

Accuracy alone hides failures on minority classes. The confusion matrix reveals exactly where misclassifications occur — e.g., "the model is great at catching spam but frequently marks valid emails as spam."

## Multiclass extension

For N classes, the confusion matrix is N×N. The diagonal is correct predictions; off-diagonal entries are misclassifications.

## Related

- [[Precision]]
- [[Recall]]
- [[F1 Score]]
- [[Class Imbalance]]
- [[Classification Fine-Tuning]]
