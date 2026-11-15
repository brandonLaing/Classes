---
tags: [concept]
type: concept
courses: [CS490]
---
# Instruction Dataset

A dataset of structured (instruction, input, output) triples used for [[Instruction Fine-Tuning]]. Each entry tells the model what task to perform, provides optional context, and shows the correct response.

```python
{
  'instruction': 'Identify the correct spelling of the following word.',
  'input': 'Ocassion',
  'output': "The correct spelling is 'Occasion.'"
}
```

| Field | Required | Role |
|---|---|---|
| `instruction` | Yes | The task description |
| `input` | No | Optional additional context or data |
| `output` | Yes | The desired model response |

Before training, entries are wrapped in a **prompt template** (e.g., [[Alpaca Prompt Style]]) that formats them into a consistent structure the model can learn to recognize.

**Related:** [[Instruction Fine-Tuning]] · [[Alpaca Prompt Style]] · [[Fine-Tuning]]
