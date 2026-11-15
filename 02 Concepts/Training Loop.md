---
tags: [training, fundamentals]
type: concept
courses: [CS490]
---
# Training Loop

The training loop is the iterative process by which an LLM's weights are updated to minimize the loss function. It repeats over the training data in **epochs** (full passes) broken into **batches** (small subsets per step).

## Steps per batch

```
1. Reset gradients       — clear accumulated gradients from the previous step
2. Forward pass          — run the batch through the model; compute logits and loss
3. Backward pass         — run backpropagation; compute gradients of loss w.r.t. all weights
4. Optimizer step        — update weights using the gradients (e.g., AdamW)
5. Repeat for next batch
```

## Key terms

- **Epoch** — one full pass over the entire training dataset
- **Batch** — a small subset of the data processed in one step
- **Batch size** — number of training examples per step; larger = more stable gradients but more memory
- **Learning rate** — how large each weight update step is; too high → unstable; too low → slow

## Monitoring

Track both training loss and validation loss over time:

| Pattern | Interpretation |
|---|---|
| Both decreasing | Model is learning; continue training |
| Train ↓, Val ↓ (Val higher) | Normal; some gap is expected |
| Train ↓, Val → or ↑ | [[Overfitting]] — model memorizing training data |
| Both high and flat | Underfitting — model too simple or learning rate too low |

## Related

- [[Backpropagation]]
- [[AdamW]]
- [[Cross-Entropy Loss]]
- [[Overfitting]]
- [[Pretraining]]
