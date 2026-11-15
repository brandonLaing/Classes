---
tags: [traditional-ml, architecture]
type: concept
courses: [CS490]
---
# Bag-of-Words (BoW)

Bag-of-Words is a simple text representation used in traditional NLP and [[Feature Engineering]]. It represents a document as an unordered collection of word counts, ignoring grammar and word order.

## How it works

Given the sentence: *"The cat sat on the mat"*

The BoW representation counts word occurrences:
```
{ "the": 2, "cat": 1, "sat": 1, "on": 1, "mat": 1 }
```

This vector is then used as input to a model like [[Naive Bayes]] or [[SVM]].

## Limitation: no order or context

BoW treats *"Dog bites man"* and *"Man bites dog"* as identical — word order is lost entirely. This makes it blind to meaning that depends on context or structure.

## Contrast with LLMs

LLMs use [[Attention]] mechanisms to model relationships between all tokens in a sequence, preserving order and capturing long-range dependencies. This is fundamentally more powerful than BoW.

## Variants

- **TF-IDF** — weights words by how unique they are to a document (downweights common words like "the")
- **N-grams** — captures short phrases (e.g., bigrams: "New York", "machine learning")

## Related

- [[Feature Engineering]]
- [[SVM]]
- [[Naive Bayes]]
- [[Attention]]
