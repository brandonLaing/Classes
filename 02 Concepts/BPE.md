---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# BPE
**Byte Pair Encoding**

BPE is a subword [[Tokenization]] algorithm used by GPT-2, GPT-3, GPT-4, and many other modern LLMs. It finds a vocabulary of frequently occurring character sequences by iteratively merging the most common pairs.

## How it works

1. Start with every character as its own token
2. Count all adjacent token pairs in the corpus
3. Merge the most frequent pair into a new single token
4. Repeat until the vocabulary reaches the desired size

### Example

```
Corpus: "low", "lower", "newest", "widest"

Initial vocab: l, o, w, e, r, n, s, t, i, d

Step 1: most frequent pair is "e" + "s" → merge to "es"
Step 2: "es" + "t" → "est"
...continuing until vocab size reached
```

## Why BPE?

- **No `[UNK]` needed** — any character sequence can be encoded (falls back to characters/bytes if unseen)
- **Handles rare and new words** — splits them into known subwords
- **Language-agnostic** — works across different languages and scripts
- **Balances efficiency** — common words get single tokens; rare words split into subwords

## Vocabulary size

The vocabulary size is a **hyperparameter** set before training. GPT-2 uses 50,257; modern models use ~100,000.

## Contrast with simple tokenizers

A simple whitespace/punctuation tokenizer requires `[UNK]` for out-of-vocabulary words and fails on new vocabulary (names, technical terms, non-English words).

## Related

- [[Tokenization]]
- [[Vocabulary]]
- [[Token]]
- [[Special Tokens]]
- [[Token ID]]
