---
tags: [fundamentals]
type: concept
courses: [CS490]
---
# Token

A token is the basic unit of text that a language model processes. Text is broken into tokens before being fed to a model — this process is called [[Tokenization]].

## What counts as a token?

Tokens are typically words or subwords. A single word can map to one or multiple tokens depending on the tokenizer:

- Common words: `"cat"` → 1 token
- Contractions: `"can't"` → 2 tokens (`"can"`, `"'t"`)
- Rare/long words: `"unbelievable"` → may split into subword pieces

## Why subwords?

Using subwords (rather than full words) keeps the vocabulary size manageable while still handling rare and unknown words. For example, a word the model has never seen can be broken into familiar subword pieces.

## Special tokens

Models use special tokens to mark structure:
- `<BOS>` — Beginning of Sequence
- `<EOS>` — End of Sequence
- `[MASK]` — Used in [[Masked Language Model|masked language models]] like [[BERT]]

## Tool

You can visualize how text gets tokenized at [platform.openai.com/tokenizer](https://platform.openai.com/tokenizer)

## Related

- [[Tokenization]]
- [[Language Model]]
- [[Next-Token Prediction]]
