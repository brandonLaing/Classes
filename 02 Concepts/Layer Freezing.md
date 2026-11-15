---
tags: [training, architecture]
type: concept
courses: [CS490]
---
# Layer Freezing

Layer freezing is a fine-tuning technique where some model parameters are set to non-trainable (frozen) while others remain trainable. Only the unfrozen parameters are updated during training.

## Why freeze layers?

Pretrained LLMs learn a hierarchy of knowledge:
- **Lower layers** — general linguistic patterns: grammar, syntax, morphology
- **Upper layers** — task-specific, higher-level semantics

For a new task, the lower layers' general knowledge transfers well — there's no need to retrain them. Freezing them:
- Reduces the number of trainable parameters → less compute, less memory
- Prevents catastrophic forgetting (overwriting general knowledge)
- Reduces [[Overfitting]] risk on small task-specific datasets

## In PyTorch

```python
# Freeze all parameters
for param in model.parameters():
    param.requires_grad = False

# Selectively unfreeze
for param in model.out_head.parameters():      # classification head
    param.requires_grad = True
for param in model.trf_blocks[-1].parameters(): # final transformer block
    param.requires_grad = True
for param in model.final_norm.parameters():     # final layer norm
    param.requires_grad = True
```

## Typical fine-tuning strategy

| Layers | Frozen? | Rationale |
|---|---|---|
| Embedding layers | Yes | General token/position knowledge |
| Lower transformer blocks (1–10) | Yes | Grammar, syntax, general semantics |
| Top transformer block(s) | No | Task-specific feature extraction |
| [[Classification Head]] | No | Task-specific output mapping |
| Final [[Layer Normalization]] | No | Normalize representations for new head |

## Relationship to PEFT

Layer freezing is the simplest form of **parameter-efficient fine-tuning (PEFT)**. More advanced methods like **LoRA** (Low-Rank Adaptation) freeze the original weights but add small trainable matrices alongside them.

## Related

- [[Classification Fine-Tuning]]
- [[Fine-Tuning]]
- [[Classification Head]]
- [[Overfitting]]
- [[Transformer Block]]
