---
tags: [training, fundamentals]
type: concept
courses: [CS490]
---
# Backpropagation

Backpropagation (backprop) is the algorithm that computes the gradient of the loss function with respect to every weight in the neural network. These gradients tell the optimizer which direction to adjust each weight to reduce the loss.

## How it works

Backpropagation applies the **chain rule** of calculus, working backward through the network from the loss to the inputs:

```
∂Loss/∂w = ∂Loss/∂output × ∂output/∂hidden × ∂hidden/∂w
```

For a deep model like GPT (96 layers in GPT-3), this chain of derivatives is computed efficiently in a single backward pass using automatic differentiation (PyTorch's `loss.backward()`).

## In the training loop

```
forward pass  → compute loss
backward pass → loss.backward() computes all gradients
optimizer     → uses gradients to update weights
```

## Key insight

The gradient tells each weight: "if you increase by a small amount, the loss increases/decreases by this much." The optimizer then moves the weight in the direction that decreases the loss.

## Why deep networks are hard

Gradients can vanish (shrink to near-zero) or explode (grow uncontrollably) as they propagate backward through many layers. [[Residual Connections]] and [[Layer Normalization]] both help mitigate this.

## Related

- [[Training Loop]]
- [[AdamW]]
- [[Cross-Entropy Loss]]
- [[Residual Connections]]
- [[Layer Normalization]]
