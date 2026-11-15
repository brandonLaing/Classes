---
tags: [concept]
type: concept
courses: [CS490]
---
# Alpaca Prompt Style

A structured prompt template used in [[Instruction Fine-Tuning]], developed by Stanford. Wraps each (instruction, input, output) entry into a multi-line format with explicit section headers so the model learns to recognize task boundaries.

```
Below is an instruction that describes a task. Write a response
that appropriately completes the request.

### Instruction:
<task description>

### Input:
<optional context>

### Response:
<desired output>
```

**Why it matters:** the format of the prompt significantly impacts model behavior. The model is trained on this exact structure, so inference prompts must match it. Alternative styles (e.g., [[Phi-3 Prompt Style]] with `<|user|>` / `<|assistant|>` tokens) produce models with different response patterns.

**Related:** [[Instruction Fine-Tuning]] · [[Instruction Dataset]]
