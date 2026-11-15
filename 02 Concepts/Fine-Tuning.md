---
tags: [training]
type: concept
courses: [CS490]
---
# Fine-Tuning

Fine-tuning is the second stage of LLM development, where a pretrained [[Foundation Model]] is further trained on a smaller, labeled dataset to specialize its behavior for a specific task or domain.

## Two stages of LLM development

1. **Pretraining** — self-supervised training on massive raw text → general language understanding
2. **Fine-tuning** — supervised training on labeled task-specific data → specialized behavior

## Two main approaches

### [[Instruction Fine-Tuning]]
- Trains on (instruction, answer) pairs
- Teaches the model to follow directions
- Used for: assistants, chatbots
- Example: `"Summarize this article"` → `[correct summary]`

### [[Classification Fine-Tuning]]
- Trains on (text, label) pairs
- Teaches the model to categorize inputs
- Used for: spam filtering, content moderation, sentiment analysis
- Example: Email → `"Spam"` / `"Not Spam"`

## Why fine-tune instead of prompt?

- Better performance on specialized tasks
- More consistent, controlled output
- Can encode domain knowledge not in the base model
- Examples: [[BloombergGPT]] (finance), Med-PaLM (medicine)

## Parameter-efficient fine-tuning (PEFT)

Full fine-tuning updates all model weights, which is expensive. Techniques like **LoRA** (Low-Rank Adaptation) update only a small subset of parameters, making fine-tuning much cheaper.

## Related

- [[Foundation Model]]
- [[Instruction Fine-Tuning]]
- [[Classification Fine-Tuning]]
- [[Supervised Learning]]
- [[BloombergGPT]]
