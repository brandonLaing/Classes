---
tags: [application, fundamentals]
type: concept
courses: [CS490]
---
# ROUGE

ROUGE (Recall-Oriented Understudy for Gisting Evaluation) is an automatic metric for evaluating text summarization and other generation tasks. Where [[BLEU]] focuses on precision, ROUGE focuses on **recall** — how much of the reference text is covered by the generated output.

## Variants

| Variant | What it measures |
|---|---|
| **ROUGE-1** | Unigram (single token) overlap |
| **ROUGE-2** | Bigram (two-token sequence) overlap |
| **ROUGE-L** | Longest Common Subsequence — captures sentence-level structure |

## Intuition

```
ROUGE-N recall = (matched n-grams in output) / (total n-grams in reference)
```

High recall means the output covers most of the important content in the reference.

## Strengths and weaknesses

| Strength | Weakness |
|---|---|
| Standard for summarization benchmarks | Ignores semantics and paraphrasing |
| Fast and reproducible | Same content with different words scores low |
| Interpretable | Requires a reference summary |

## When to use

Best for **summarization** evaluation where coverage of key information matters. Also used for abstractive QA evaluation.

## Related

- [[BLEU]]
- [[BERTScore]]
- [[LLM-as-a-Judge]]
