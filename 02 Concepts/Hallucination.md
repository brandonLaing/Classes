---
tags: [fundamentals, application]
type: concept
courses: [CS490]
---
# Hallucination

Hallucination refers to when an LLM generates text that is factually incorrect, nonsensical, or not grounded in its input — but presented with apparent confidence. It is one of the most significant reliability challenges in deploying LLMs.

## Types

| Type | Description | Example |
|---|---|---|
| **Factual hallucination** | States false information as fact | Inventing a citation that doesn't exist |
| **Intrinsic hallucination** | Contradicts the provided source material | Summarizing a document with wrong details |
| **Extrinsic hallucination** | Adds information not in the source, can't be verified | Inventing extra details in a summary |

## Why it happens

- LLMs are trained to produce fluent, high-probability text — not necessarily accurate text
- Next-token prediction can "fill in" plausible-sounding but wrong information
- The model has no explicit mechanism to distinguish what it "knows" from what it's inferring
- Knowledge is frozen at training cutoff; the model may confidently state outdated facts

## Mitigation strategies

| Strategy | How |
|---|---|
| [[Retrieval-Augmented Generation\|RAG]] | Ground responses in retrieved documents; model cites sources |
| [[Fine-Tuning]] | Adapt to a domain; reduce out-of-distribution generation |
| Factual consistency checks | Post-generation verification (another model or rules) |
| Low [[Temperature Scaling\|temperature]] | Reduce randomness; more conservative output |
| [[LLM-as-a-Judge]] | Evaluate factual consistency of outputs |

## Evaluation

**TruthfulQA** — a benchmark measuring how often models give truthful vs. hallucinated answers. GPT-4's technical report benchmarked models on this dataset.

## Related

- [[Retrieval-Augmented Generation]]
- [[LLM-as-a-Judge]]
- [[Temperature Scaling]]
- [[Fine-Tuning]]
- [[Pretraining]]
