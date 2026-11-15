---
tags: [fundamentals]
type: concept
courses: [CS490]
---
# Language Model

A language model encodes statistical information about one or more languages. Given a sequence of [[Token|tokens]], it assigns probabilities to what comes next — or in the case of a [[Masked Language Model]], what fits in a gap.

## Types

- **[[Masked Language Model]]** — predicts missing tokens using both left and right context (e.g., [[BERT]])
- **[[Autoregressive Language Model]]** — predicts the next token using only preceding tokens (e.g., [[GPT-4]])

## History

Language models have existed since the 1950s. Claude Shannon's 1951 paper *Prediction and Entropy of Printed English* laid early groundwork by modeling statistical patterns in text.

## Scale

Modern language models are referred to as [[Large Language Model|Large Language Models (LLMs)]] when trained at massive scale — billions of parameters on trillions of tokens. See: [[Scale]]

## Related

- [[Tokenization]]
- [[Self-Supervised Learning]]
- [[Generative AI]]
