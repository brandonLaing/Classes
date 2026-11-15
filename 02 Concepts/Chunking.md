---
tags: [application, fundamentals]
type: concept
courses: [CS490]
---
# Chunking

Chunking is the process of splitting documents into smaller segments before embedding and indexing for [[Retrieval-Augmented Generation|RAG]]. It is a critical preprocessing step because LLMs have limited context windows and retrieving precise passages is more useful than retrieving entire documents.

## Why chunk?

- Full documents are often too long to embed meaningfully in a single vector
- Retrieving a 500-token passage is more precise than retrieving a 50,000-token book
- Smaller chunks allow the retriever to return more relevant, targeted content

## Chunking parameters

**Unit:** what to split on — characters, words, sentences, paragraphs, or tokens. Token-based chunking is most common for LLM pipelines.

**Chunk size:** how many tokens/words per chunk. Typical range: 256–1024 tokens.

**Overlap:** adjacent chunks share some content at their boundaries to prevent losing context at split points. A 10–20% overlap is common.

```
Document: [  chunk 1  |  chunk 2  |  chunk 3  ]
With overlap: [chunk1][←overlap→][chunk2][←overlap→][chunk3]
```

## Size trade-offs

| Chunk size | Benefits | Drawbacks |
|---|---|---|
| Small (e.g., 256 tokens) | More diverse retrieval; more precise matching | May lack context to answer the question |
| Large (e.g., 1024 tokens) | Better local context; fewer boundary issues | Fewer chunks fit in context window; less precise |

## Augmentation

Adding metadata to each chunk improves retrieval:
- Document title, section heading
- AI-generated summary of the chunk's content
- Surrounding context from the original document (contextual retrieval)

## Related

- [[Retrieval-Augmented Generation]]
- [[Vector Database]]
- [[Semantic Search]]
- [[Reranking]]
