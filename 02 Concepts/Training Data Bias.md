---
type: concept
courses: [CS461, CS490, CS304]
aliases: ["Data Bias", "AI Bias", "Algorithmic Bias", "Selection Bias"]
tags: [ai, ethics]
---
# Training Data Bias

**In one sentence:** AI systems inherit the biases of the data they learn from — including what people *chose* to collect and label.

## From class ([[CS461 2026-09-02]])
*"We inherently give AIs things we find interesting to train on, so we bias it against things we don't find interesting."* — selection bias starts before any algorithm runs.

## Forms
| Bias | Example |
|---|---|
| Selection / sampling | Data only from people who are online ([[Digital Divide]]) |
| Label bias | Annotators' opinions baked into labels |
| [[Class Imbalance]] | Rare classes under-represented |
| Historical bias | Past discrimination in hiring or lending data |
| Curation bias | What goes into an [[Instruction Dataset]] |

## Ethical lens (CS304)
- [[Act Utilitarianism]] maximizes total accuracy and can ignore a small group hurt by errors.
- [[Rawls's Theory of Justice]] asks how the least advantaged are affected.
- The [[Neutrality Thesis]] fails: the model isn't neutral if the data isn't.

## Related
- [[Ethics & Bias in Computing]] · [[Hallucination]]
