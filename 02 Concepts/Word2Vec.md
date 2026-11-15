---
tags: [traditional-ml, architecture]
type: concept
courses: [CS490]
---
# Word2Vec

Word2Vec is a family of shallow neural network models (Google, 2013) that produce **static word [[Embeddings]]** — one fixed vector per word, trained on a large text corpus.

## Key idea

Words that appear in similar contexts should have similar vector representations. Word2Vec operationalizes this through two training objectives:

- **CBOW (Continuous Bag of Words)** — predict the center word from surrounding context words
- **Skip-gram** — predict context words from the center word

## Famous property: vector arithmetic

```
king − man + woman ≈ queen
```

Semantic relationships are encoded as directions in embedding space.

## Limitation: static

Word2Vec produces one vector per word — the word "bank" always has the same embedding regardless of whether the context is financial or geographic. This is solved by [[Contextual Embeddings]] in LLMs.

## Related

- [[Embeddings]]
- [[Contextual Embeddings]]
- [[GloVe]]
- [[Attention]]
