---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Embeddings

An **embedding** is a dense numerical vector that represents a token (or word, sentence, image, etc.) in a continuous vector space. Vectors that are close together represent semantically similar concepts.

## Why embeddings?

Neural networks work with numbers, not strings. [[Token ID|Token IDs]] are integers but don't encode meaning — ID 500 isn't "between" ID 499 and ID 501 meaningfully. Embeddings map each token ID to a learned vector that captures semantic relationships.

## How LLMs create embeddings

An `nn.Embedding` layer (PyTorch) is essentially a lookup table — a matrix of shape **[V × D]**, where:
- **V** = [[Vocabulary]] size
- **D** = embedding dimension

Given a [[Token ID]], the embedding layer returns the corresponding row of this matrix. The matrix values are **learned via backpropagation** during training.

## Embedding dimensions

| Model | Embedding Dimension |
|---|---|
| GPT-2 | 768 |
| GPT-3 | 12,288 |
| GPT-4 | up to ~16,000 |

## Types of embeddings

- **Token embeddings** — one vector per token in the vocabulary
- **[[Positional Embeddings]]** — encode position in sequence; added to token embeddings before processing
- **Word embeddings** (standalone models) — [[Word2Vec]], [[GloVe]]
- **Sentence embeddings** — encode entire sentences (used in semantic search, RAG)
- **Multimodal embeddings** — encode images and text into a shared space (e.g., CLIP)

## Static vs. Contextual

| Type | Description | Examples |
|---|---|---|
| [[Static Embeddings\|Static]] | One fixed vector per word regardless of context | [[Word2Vec]], [[GloVe]] |
| [[Contextual Embeddings\|Contextual]] | Vector changes based on surrounding context | All LLM embeddings; updated through [[Attention]] layers |

The word "bank" gets the same vector in Word2Vec but different vectors in an LLM depending on context ("river bank" vs. "bank account").

## Related

- [[Token ID]]
- [[Vocabulary]]
- [[Positional Embeddings]]
- [[Contextual Embeddings]]
- [[Word2Vec]]
- [[GloVe]]
- [[Attention]]
- [[Retrieval-Augmented Generation]]
