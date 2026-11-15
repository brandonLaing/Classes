---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Vocabulary

In NLP and LLMs, the **vocabulary** is the complete set of tokens a model knows, each assigned a unique integer **[[Token ID]]**. The vocabulary is fixed at training time.

## Structure

The vocabulary acts as a lookup dictionary:

```
Token string  →  Token ID
"hello"       →  7592
"world"       →  1917
"<|endoftext|>"  →  50256
```

The inverse mapping (ID → string) enables **decoding** — converting model outputs back to readable text.

## Vocabulary size examples

| Model | Vocab Size |
|---|---|
| GPT-2 | 50,257 |
| GPT-3/4 | ~100,000 |
| LLaMA 2 | 32,000 |

Larger vocabularies mean fewer tokens per word (more efficient) but larger [[Embeddings]] matrices.

## Relation to BPE

Modern models build their vocabulary using [[BPE]] (Byte Pair Encoding), which learns subword units from training data rather than using full words.

## Related

- [[Token]]
- [[Token ID]]
- [[Tokenization]]
- [[BPE]]
- [[Special Tokens]]
- [[Embeddings]]
