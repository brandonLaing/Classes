---
tags: [concept]
type: concept
courses: [CS490]
---
# Ollama

A local application for downloading and running open-weight LLMs (e.g., Meta's Llama 3, Mistral) on your own machine without sending data to an external API. Used in this course as the tool for [[LLM-as-a-Judge]] evaluation of fine-tuned models.

**Key properties:**
- Runs entirely locally — no data leaves the machine
- Supports many open-weight models via a simple CLI
- Provides an HTTP API compatible with standard LLM client libraries
- Efficient inference on consumer hardware

**In this course:** Ollama runs Llama 3 8B as a judge to automatically score the instruction fine-tuned model's responses on a 0–100 scale.

**Related:** [[LLM-as-a-Judge]] · [[Instruction Fine-Tuning]]
