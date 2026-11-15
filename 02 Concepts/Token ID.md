---
tags: [fundamentals]
type: concept
courses: [CS490]
---
# Token ID

A **Token ID** (also called an input ID or token index) is the integer assigned to each [[Token]] in the model's [[Vocabulary]]. Neural networks cannot process strings directly — they only work with numbers — so every token is converted to its corresponding ID before being fed into the model.

## Pipeline position

```
Raw text
   ↓ [[Tokenization]]
Tokens (strings)
   ↓ Vocabulary lookup
Token IDs (integers)
   ↓ Embedding layer
[[Embeddings]] (vectors)
```

## Example

```python
tokenizer.encode("Hello, world")
# → [15496, 11, 995]  ← token IDs

tokenizer.decode([15496, 11, 995])
# → "Hello, world"
```

## Related

- [[Token]]
- [[Vocabulary]]
- [[Tokenization]]
- [[Embeddings]]
