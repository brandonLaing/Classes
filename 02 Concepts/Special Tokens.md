---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Special Tokens

Special tokens are reserved entries in the [[Vocabulary]] that mark structural boundaries in a sequence rather than representing actual text. They give the model signals about sequence structure, task type, or padding.

## Common special tokens

| Token | Meaning | Used in |
|---|---|---|
| `<\|endoftext\|>` | End of document / separator | GPT-2, GPT models |
| `[BOS]` | Beginning of Sequence | General purpose |
| `[EOS]` | End of Sequence | General purpose |
| `[PAD]` | Padding (fills short sequences in a batch) | Batched training |
| `[UNK]` | Unknown token (for words not in vocab) | Older tokenizers |
| `[CLS]` | Classification token | BERT |
| `[SEP]` | Separator between segments | BERT |
| `[MASK]` | Masked position to predict | BERT pretraining |

## BPE and `[UNK]`

[[BPE]] tokenizers generally **do not need `[UNK]`** because they can fall back to individual characters (or even bytes) for any input, guaranteeing every string can be encoded.

## Related

- [[Token]]
- [[Vocabulary]]
- [[BPE]]
- [[Tokenization]]
- [[Masked Language Model]]
