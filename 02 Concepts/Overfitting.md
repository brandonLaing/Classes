---
tags: [training, fundamentals]
type: concept
courses: [CS490]
---
# Overfitting

Overfitting occurs when a model learns the training data too well — memorizing specific patterns and noise rather than learning generalizable rules. The result is high performance on training data but poor performance on unseen data.

## How to detect it

Track both training loss and validation loss during the [[Training Loop]]:

```
Epoch 1:  train loss 2.4 | val loss 2.5  ← normal
Epoch 5:  train loss 1.8 | val loss 1.9  ← normal
Epoch 10: train loss 1.2 | val loss 2.1  ← overfitting!
Epoch 15: train loss 0.8 | val loss 2.9  ← severe overfitting
```

When validation loss starts rising while training loss continues falling, the model is overfitting.

## Causes

- Model is too large for the amount of training data
- Training for too many epochs
- Too little data diversity

## Mitigation strategies

| Strategy | How it helps |
|---|---|
| [[Dropout]] | Randomly drops neurons during training; prevents co-adaptation |
| [[AdamW]] weight decay | Penalizes large weights; encourages simpler models |
| Early stopping | Stop training when validation loss stops improving |
| More training data | More diverse examples → better generalization |
| Data augmentation | Artificially expand the training set |

## In LLM pretraining

Large-scale pretraining on trillions of tokens rarely overfits — there's more data than the model can memorize. Overfitting is more common during [[Fine-Tuning]] on small task-specific datasets.

## Related

- [[Training Loop]]
- [[Dropout]]
- [[AdamW]]
- [[Fine-Tuning]]
