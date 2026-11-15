---
tags: [training, fundamentals]
type: concept
courses: [CS490]
---
# Class Imbalance

Class imbalance occurs when a classification dataset has significantly more examples of some classes than others. It causes models to be biased toward the majority class, appearing accurate while failing on minority classes.

## Example

SMS Spam dataset: 4,825 ham vs. 747 spam (~6.5:1 ratio). A model that always predicts "ham" would achieve 86.6% accuracy while detecting zero spam — useless.

## Why it's a problem

The [[Cross-Entropy Loss]] averages across all examples. When the majority class dominates, the loss signal from minority class examples is drowned out. The model learns to ignore them.

## Solutions

| Method | Description | Notes |
|---|---|---|
| **Undersampling** | Reduce majority class to match minority | Simple; loses data |
| **Oversampling** | Duplicate minority class samples | Simple; may overfit |
| **SMOTE** | Generate synthetic minority examples | More data diversity |
| **Stratified sampling** | Maintain class proportions in every split | Good for splits |
| **Class-weighted loss** | Weight minority class loss higher | No data change needed |

## In the spam example

Undersampling was used: reduce 4,825 ham → 747 ham, giving 747 + 747 = 1,494 balanced samples at 1:1 ratio.

## Evaluation caveat

When classes are imbalanced, accuracy alone is misleading. Use [[Precision]], [[Recall]], [[F1 Score]], or [[Confusion Matrix]] instead.

## Related

- [[Classification Fine-Tuning]]
- [[Precision]]
- [[Recall]]
- [[F1 Score]]
- [[Confusion Matrix]]
- [[Overfitting]]
