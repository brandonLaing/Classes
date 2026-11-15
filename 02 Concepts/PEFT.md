---
tags: [training]
type: concept
courses: [CS490]
---
# PEFT

PEFT (Parameter-Efficient Fine-Tuning) is a family of techniques that adapt pretrained LLMs to new tasks by training only a small number of new parameters rather than updating the full model.

## Why it matters

[[Fine-Tuning|Full fine-tuning]] of a large model requires:
- Gradient computation for all billions of parameters
- Optimizer state (e.g., [[AdamW]] stores 2 vectors per parameter)
- A separate full model copy per task

PEFT methods train far fewer parameters — often <1% of the total — while achieving performance close to or matching full fine-tuning.

## Major PEFT methods

| Method | Approach | Trainable params |
|---|---|---|
| **[[Layer Freezing]]** | Freeze lower layers; train upper layers + head | Varies (e.g., top block + head) |
| **[[LoRA]]** | Low-rank adapter matrices alongside frozen weights | ~0.1–1% of total |
| **[[QLoRA]]** | LoRA on a 4-bit quantized base | ~0.1–1% of total |
| **Prefix Tuning** | Prepend learned "virtual tokens" to every layer | Very few |
| **Prompt Tuning** | Soft prompt prepended to input only | Tiny |
| **Adapters** | Small bottleneck modules inserted between layers | ~1–5% |

## Trade-offs vs. full fine-tuning

| | Full Fine-Tuning | PEFT |
|---|---|---|
| Performance | Ceiling | Near-ceiling on most tasks |
| Memory | High (optimizer state) | Low |
| Storage (per task) | Full model copy | Small adapter |
| Multi-task serving | One model per task | One base + many adapters |

## Multi-task serving

A key PEFT advantage: deploy **one frozen base model** and swap lightweight adapters per task at runtime — much cheaper than hosting a separate full model per task.

## Related

- [[LoRA]]
- [[QLoRA]]
- [[Layer Freezing]]
- [[Fine-Tuning]]
- [[Foundation Model]]
