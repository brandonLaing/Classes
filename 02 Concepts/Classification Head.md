---
tags: [architecture, training]
type: concept
courses: [CS490]
---
# Classification Head

A classification head is a linear layer added to the top of a pretrained LLM to produce class scores instead of next-token probabilities. It replaces the original vocabulary projection layer when [[Classification Fine-Tuning|fine-tuning for classification]].

## What it replaces

| | Original output head | Classification head |
|---|---|---|
| Layer | `nn.Linear(emb_dim, vocab_size)` | `nn.Linear(emb_dim, num_classes)` |
| Output | Logit per vocabulary token | Logit per class |
| Example (GPT-2) | `Linear(768, 50257)` | `Linear(768, 2)` for spam/ham |
| Use | Text generation | Classification |

## Why it works

The pretrained model's hidden representations already encode rich semantic information. The classification head simply learns a mapping from this existing representation space to the task's class labels — it doesn't need to learn language understanding from scratch.

## Training

The classification head is randomly initialized and then trained via [[Cross-Entropy Loss]] and [[AdamW]]. Lower model layers are typically [[Layer Freezing|frozen]] so only the head (and possibly the final transformer block) are updated.

## Inference

Only the output at the **last token position** is passed to the classification head:

```python
logits = model(input_ids)[:, -1, :]     # shape: [batch, num_classes]
predicted_class = logits.argmax(dim=-1)
```

The last token aggregates context from the entire input via [[Causal Masking|causal attention]].

## Related

- [[Classification Fine-Tuning]]
- [[Layer Freezing]]
- [[Fine-Tuning]]
- [[Logits]]
- [[Cross-Entropy Loss]]
- [[GPT-2]]
