---
tags: [traditional-ml, architecture]
type: concept
courses: [CS490]
---
# GloVe
**Global Vectors for Word Representation**

GloVe (Stanford, 2014) is another **static word [[Embeddings|embedding]]** method. Unlike [[Word2Vec]], which trains on local context windows, GloVe trains on global word-word co-occurrence statistics across the entire corpus.

## Key idea

GloVe builds a co-occurrence matrix — how often each word appears near every other word across the corpus — then factorizes it to produce vectors where dot products approximate log co-occurrence probabilities.

## Word2Vec vs. GloVe

| | Word2Vec | GloVe |
|---|---|---|
| Training signal | Local context window | Global co-occurrence matrix |
| Training method | Neural network (SGD) | Matrix factorization |
| Speed | Faster on large corpora | Slower to build co-occurrence matrix |
| Quality | Similar in practice | Similar in practice |

## Limitation: static

Like [[Word2Vec]], GloVe produces one vector per word regardless of context. See [[Contextual Embeddings]] for the LLM-era alternative.

## Related

- [[Embeddings]]
- [[Word2Vec]]
- [[Contextual Embeddings]]
