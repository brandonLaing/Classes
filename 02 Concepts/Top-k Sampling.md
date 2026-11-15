---
tags: [fundamentals, application]
type: concept
courses: [CS490]
---
# Top-k Sampling

Top-k sampling restricts text generation to only the k most probable tokens at each step. All other tokens are zeroed out before sampling, preventing very unlikely tokens from ever being selected.

## How it works

```python
logits = model(input_ids)[:, -1, :]
# Zero out all but the top-k tokens
top_k_logits, top_k_indices = torch.topk(logits, k=50)
# Sample from the remaining k tokens
probs = softmax(top_k_logits)
next_token = sample(probs)
```

## Effect

- Prevents wildly improbable tokens from appearing (no "the cat sat on the [piano|quasar|democracy]")
- Maintains diversity within the plausible set of next tokens
- The value of k is a hyperparameter: larger k = more diversity; smaller k = more focused

## Typical values

- k = 50 is a common default
- k = 1 → equivalent to [[Greedy Decoding]]

## Limitation

The top-k set has fixed size regardless of the distribution's shape. If the top-50 tokens all have near-equal probability (flat distribution), k=50 is fine. But if one token has 99% probability, including 49 other tokens introduces unnecessary noise.

**Nucleus (top-p) sampling** addresses this by dynamically choosing the set size based on cumulative probability.

## Often combined with temperature

A common generation setup: apply [[Temperature Scaling]] first (to adjust the distribution's sharpness), then top-k (to clip the tail):

```
logits → ÷ temperature → softmax → top-k filter → sample
```

## Related

- [[Greedy Decoding]]
- [[Temperature Scaling]]
- [[Softmax]]
- [[Logits]]
