---
tags: [concept]
type: concept
courses: [CS490]
---
# Phi-3 Prompt Style

A prompt template used in [[Instruction Fine-Tuning]], developed by Microsoft for the Phi-3 model family. Uses special role tokens to separate the user instruction from the assistant response, rather than section headers.

```
<|user|>
Identify the correct spelling of the following word: 'Ocassion'

<|assistant|>
The correct spelling is 'Occasion'.
```

**Compared to [[Alpaca Prompt Style]]:**

| | Alpaca | Phi-3 |
|---|---|---|
| Format | Multi-line with `### Instruction`, `### Input`, `### Response` headers | Compact with `<|user|>` and `<|assistant|>` special tokens |
| Input field | Separate `### Input:` section | Merged into the user turn |
| Style | Verbose, explicit | Minimal, chat-like |

The model is trained on whichever template is chosen — prompts at inference time must use the same format.

**Related:** [[Alpaca Prompt Style]] · [[Instruction Fine-Tuning]] · [[Instruction Dataset]]
