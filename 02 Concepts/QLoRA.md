---
tags: [training, architecture]
type: concept
courses: [CS490]
---
# QLoRA

QLoRA (Quantized Low-Rank Adaptation) combines [[LoRA]] adapters with a 4-bit quantized frozen base model, enabling fine-tuning of very large LLMs on a single consumer or research GPU. Proposed by Dettmers et al. (2023).

## The problem it solves

[[LoRA]] reduces the trainable parameter count, but the frozen base model still occupies GPU memory in float16 or float32. For a 65B parameter model:
- float16: ~130 GB → requires multiple high-end GPUs just to load
- QLoRA (4-bit): ~35 GB → fits on a single 48 GB GPU

## How it works

1. **Quantize the base model to 4-bit NF4** (NormalFloat4 — a data type optimized for normally distributed weights)
2. **Apply LoRA adapters in full precision (bfloat16)** on top of the quantized base
3. **Double quantization** — quantize the quantization constants themselves for additional memory savings
4. Dequantize only during the forward pass computation, immediately re-quantize after

```
Frozen base (4-bit NF4) + Trainable adapters (bfloat16)
```

## Memory comparison (65B model)

| Method | GPU memory needed |
|---|---|
| Full fine-tuning (float16) | >780 GB |
| LoRA (float16 base) | ~130 GB |
| QLoRA (4-bit base) | ~48 GB |

## Trade-off

4-bit quantization introduces a small accuracy loss in the base model's representations. In practice, QLoRA models typically match or come close to full float16 LoRA fine-tuning on most tasks.

## Related

- [[LoRA]]
- [[PEFT]]
- [[Fine-Tuning]]
- [[Layer Freezing]]
