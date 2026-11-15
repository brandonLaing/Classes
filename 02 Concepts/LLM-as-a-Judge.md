---
tags: [application, fundamentals]
type: concept
courses: [CS490]
---
# LLM-as-a-Judge

LLM-as-a-Judge is an evaluation paradigm where a capable language model is used to assess the outputs of another (typically weaker) model. It scales better than human evaluation while capturing nuance that lexical metrics like [[BLEU]] and [[ROUGE]] miss.

## What the judge can do

- **Score a single response** — rate fluency, factuality, safety, etc. on a rubric
- **Compare two responses** — decide which of two outputs is better (comparative/pairwise evaluation)
- **Evaluate against a reference** — check faithfulness to source material

## Why prompting matters

The judge's behavior depends heavily on the prompt. A good judge prompt must specify:
1. The task being evaluated
2. The evaluation criteria (e.g., accuracy, coherence, safety)
3. The scoring system (e.g., 1–5 scale with definitions)

Vague prompts produce unreliable and inconsistent scores.

## Known biases

| Bias | Description |
|---|---|
| **Leniency bias** | LLM judges tend to rate outputs higher than humans would |
| **Position bias** | In pairwise comparisons, the judge may favor whichever response appears first |
| **Self-preference** | A model may prefer outputs similar to its own style |

**Best practices:** use a stronger model to evaluate a weaker one; randomize response order in pairwise comparisons; use structured rubrics.

## Comparative evaluation

Also called **pairwise evaluation**: directly compare two model responses and ask the judge which is better. Does not require a "ground truth" reference. Used in:
- **Chatbot Arena** (LMSYS) — live crowd-sourced LLM ranking
- **Model selection** when benchmark scores plateau (**benchmark saturation**)

## Strengths vs. alternatives

| | Human | Automatic ([[BLEU]]/[[ROUGE]]) | LLM-as-a-Judge |
|---|---|---|---|
| Speed | Slow | Fast | Fast |
| Cost | High | Low | Moderate |
| Handles subjectivity | Yes | No | Yes |
| Consistency | Variable | High | Medium |

## Related

- [[BLEU]]
- [[ROUGE]]
- [[BERTScore]]
- [[Fine-Tuning]]
- [[Retrieval-Augmented Generation]]
