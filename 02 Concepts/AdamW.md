---
tags: [training]
type: concept
courses: [CS490]
---
# AdamW

AdamW is the standard optimizer used for training LLMs. It extends the Adam optimizer with **weight decay** (L2 regularization), which improves generalization.

## What an optimizer does

After [[Backpropagation]] computes the gradient for each weight, the optimizer decides how much and in which direction to update each weight. A simple approach (SGD) would be: `weight -= learning_rate × gradient`. AdamW is much smarter.

## How Adam works

Adam maintains two running statistics for each parameter:
- **m** — first moment (exponential moving average of gradients; direction)
- **v** — second moment (exponential moving average of squared gradients; magnitude)

The update rule adapts the learning rate per parameter:
```
m = β₁ × m + (1 - β₁) × gradient
v = β₂ × v + (1 - β₂) × gradient²
weight -= learning_rate × m / (√v + ε)
```

Parameters with consistently large gradients get smaller effective updates; parameters with small gradients get relatively larger updates. This makes training more stable.

## AdamW vs. Adam

**Adam's problem:** its L2 regularization interacts with the adaptive learning rate in ways that reduce the effective regularization. **AdamW** fixes this by applying weight decay directly to the weights, independently of the gradient update:

```
weight -= learning_rate × m / (√v + ε)   # gradient update
weight -= learning_rate × λ × weight      # weight decay (separate)
```

## Typical hyperparameters

| Hyperparameter | Typical value |
|---|---|
| Learning rate | 1e-4 to 3e-4 |
| β₁ | 0.9 |
| β₂ | 0.95 or 0.999 |
| Weight decay λ | 0.1 |

## Related

- [[Training Loop]]
- [[Backpropagation]]
- [[Overfitting]]
