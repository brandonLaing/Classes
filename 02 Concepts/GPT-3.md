---
tags: [model]
type: concept
courses: [CS490]
---
# GPT-3
**Generative Pre-trained Transformer 3**

GPT-3 is OpenAI's third-generation autoregressive language model, released in 2020. It became a landmark model demonstrating that [[Scale]] alone — more parameters + more data + more compute — could produce dramatically better language understanding and generation without any architectural changes.

## Key stats

| Property | Value |
|---|---|
| Parameters | 175 billion |
| Training tokens | ~300 billion |
| Training cost | ~$4.6 million |
| Release | May 2020 |

## Training data

| Dataset | Tokens | % of Training |
|---|---|---|
| CommonCrawl (filtered) | 410B | 60% |
| WebText2 | 19B | 22% |
| Books1 | 12B | 8% |
| Books2 | 55B | 8% |
| Wikipedia | 3B | 3% |

## Why it mattered

GPT-3 demonstrated strong **few-shot** and **zero-shot** capabilities — it could perform tasks it was never explicitly trained on, given only a few examples or a natural language description. This showed that scale produces general-purpose intelligence, not just narrow task performance.

## Successor

[[GPT-4]] (2023) further scaled and improved on GPT-3, adding multimodal capabilities and stronger reasoning.

## Related

- [[GPT]]
- [[GPT-4]]
- [[Scale]]
- [[Large Language Model]]
- [[Foundation Model]]
- [[Autoregressive Language Model]]
