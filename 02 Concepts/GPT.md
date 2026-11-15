---
tags: [model]
type: concept
courses: [CS490]
---
# GPT
**Generative Pre-trained Transformer**
*OpenAI*

GPT is a family of [[Autoregressive Language Model|autoregressive language models]] developed by OpenAI. They predict the next [[Token]] using only preceding tokens and are the foundation of ChatGPT.

## Versions

| Model | Parameters | Notes |
|---|---|---|
| GPT-1 | 117M | Original (2018) |
| GPT-2 | 1.5B | Released cautiously due to misuse concerns (2019) |
| GPT-3 | 170B | Major leap; enabled few-shot learning (2020) |
| GPT-4 | Unknown | Multimodal; powers ChatGPT (2023) |

## GPT-3 Training Data

GPT-3 was trained on ~300 billion tokens across CommonCrawl, WebText2, Books, and Wikipedia. Training cost ≈ $4.6M. See [[Scale]].

## Key characteristics

- **Architecture:** Transformer decoder
- **Training:** [[Self-Supervised Learning]] via [[Next-Token Prediction]]
- **Unidirectional** — only sees previous tokens (unlike [[BERT]])
- **Few-shot capable** — can adapt to tasks from examples in the prompt alone

## Related

- [[GPT-4]]
- [[Autoregressive Language Model]]
- [[Foundation Model]]
- [[Fine-Tuning]]
- [[Scale]]
