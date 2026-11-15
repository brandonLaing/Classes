---
tags: [fundamentals, application]
type: concept
courses: [CS490]
---
# Greedy Decoding

Greedy decoding is the simplest text generation strategy: at each step, always select the token with the highest probability (argmax of the [[Softmax]] output).

## How it works

```python
logits = model(input_ids)[:, -1, :]      # logits for last position
probs = softmax(logits)
next_token = argmax(probs)               # always pick the top token
```

## Properties

- **Deterministic** — same input always produces same output
- **Fast** — no sampling required
- **Often repetitive** — tends to produce safe, common phrases; loops on high-frequency patterns

## Limitation

Greedy decoding can get stuck. If "the" has the highest probability at every step, the model might generate "the the the the…". Sampling-based methods add diversity.

## Alternatives

| Strategy | Description |
|---|---|
| [[Temperature Scaling]] | Adjust the distribution's sharpness before sampling |
| [[Top-k Sampling]] | Sample from only the top-k most likely tokens |
| Nucleus (top-p) sampling | Sample from the smallest set of tokens summing to probability p |

## When to use

Best for deterministic, factual tasks where the "most likely" answer is the correct one — e.g., translation, factual Q&A, structured output.

## Related

- [[Softmax]]
- [[Logits]]
- [[Temperature Scaling]]
- [[Top-k Sampling]]
- [[Next-Token Prediction]]
