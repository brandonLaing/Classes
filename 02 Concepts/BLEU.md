---
tags: [application, fundamentals]
type: concept
courses: [CS490]
---
# BLEU

BLEU (Bilingual Evaluation Understudy) is an automatic metric for evaluating machine-generated text by measuring **n-gram overlap** between the generated output and one or more reference texts. Originally designed for machine translation.

## How it works

BLEU counts how many n-grams (sequences of 1, 2, 3, 4 tokens) in the generated text also appear in the reference:

```
BLEU ≈ precision of n-gram overlap (clipped to reference count)
     × brevity penalty (penalizes outputs shorter than reference)
```

## Example

Reference: "The cat sat on the mat."
Generated: "The cat sat on the mat."  → BLEU = 1.0 (perfect)
Generated: "A dog lay on the floor."  → BLEU ≈ 0.13 (low overlap)
Generated: "The the the the."         → low (clipping prevents repetition gaming)

## Strengths and weaknesses

| Strength | Weakness |
|---|---|
| Fast and reproducible | Ignores semantics — a perfect paraphrase scores low |
| Language-independent | Penalizes valid synonyms |
| Standard in translation benchmarks | Less useful for open-ended generation |
| Cheap to compute | Requires a reference text |

## When to use

Best suited for tasks with constrained outputs and clear reference answers: **machine translation**, **constrained text generation**. Less appropriate for summarization, dialogue, or creative writing.

## See also

[[ROUGE]] (recall-focused counterpart, used for summarization)
[[BERTScore]] (semantic similarity alternative)

## Related

- [[ROUGE]]
- [[BERTScore]]
- [[LLM-as-a-Judge]]
