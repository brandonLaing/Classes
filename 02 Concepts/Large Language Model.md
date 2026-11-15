---
tags: [fundamentals, model]
type: concept
courses: [CS490]
---
# Large Language Model (LLM)

A Large Language Model is a [[Language Model]] trained at massive [[Scale]] — billions of parameters on trillions of tokens — using [[Self-Supervised Learning]]. The result is a model with broad language understanding and emergent capabilities.

## What makes it "large"

- **Parameter count** — billions to hundreds of billions of weights (GPT-3: 170B)
- **Training data** — hundreds of billions to trillions of tokens
- **Compute** — training requires thousands of GPUs over weeks or months

## How LLMs work (high level)

1. Text is broken into [[Token|tokens]] via [[Tokenization]]
2. Tokens are converted to vectors (embeddings)
3. [[Attention]] mechanisms process relationships between all tokens
4. The model predicts the next token ([[Next-Token Prediction]])
5. Repeated sampling generates full responses

## Two types

- **[[Masked Language Model]]** (e.g., [[BERT]]) — bidirectional, good for classification
- **[[Autoregressive Language Model]]** (e.g., [[GPT]]) — left-to-right, good for generation

## Two training stages

1. **Pretraining** — [[Self-Supervised Learning]] on raw text → [[Foundation Model]]
2. **[[Fine-Tuning]]** — [[Supervised Learning]] on labeled data → specialized model

## Key advantages over traditional ML

- No manual [[Feature Engineering]]
- Transfers across tasks (zero/few-shot)
- Handles long-range context via [[Attention]]

## Related

- [[Language Model]]
- [[Foundation Model]]
- [[Generative AI]]
- [[Scale]]
- [[AI Engineer]]
