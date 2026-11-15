---
tags: [fundamentals]
type: concept
courses: [CS490]
---
# Tokenization

Tokenization is the process of breaking raw input text into [[Token|tokens]] before feeding it to a language model. It is one of the first steps in any NLP pipeline.

## Why it matters

Models don't operate on raw characters or words — they operate on tokens. The tokenizer defines the model's vocabulary: the fixed set of token IDs it knows about.

## Common tokenization strategies

- **Word-level** — each word is a token. Simple but vocabulary explodes with rare words.
- **Character-level** — each character is a token. Very flexible but sequences get very long.
- **Subword (BPE / WordPiece)** — most common in modern LLMs. Splits rare words into pieces while keeping common words intact. Used by GPT, [[BERT]], etc.

## Example

`"I can't wait"` → `["I", "can", "'t", "wait"]` (4 tokens)

## Tool

Explore tokenization interactively: [platform.openai.com/tokenizer](https://platform.openai.com/tokenizer)

## Related

- [[Token]]
- [[Language Model]]
- [[BERT]]
- [[GPT]]
