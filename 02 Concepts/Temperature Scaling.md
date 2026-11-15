---
tags: [fundamentals, application]
type: concept
courses: [CS490]
---
# Temperature Scaling

Temperature scaling is a decoding technique that controls the diversity of text generation by adjusting the sharpness of the [[Softmax]] probability distribution before sampling.

## How it works

Divide the [[Logits]] by temperature T before applying softmax:

```
P(token) = Softmax(logits / T)
```

## Effect of temperature

| Temperature | Effect on distribution | Output behavior |
|---|---|---|
| T < 1 (e.g., 0.5) | Sharper — high-probability tokens get even higher weight | Focused, deterministic, factual |
| T = 1 | No change — standard distribution | Balanced |
| T > 1 (e.g., 1.5) | Flatter — probabilities more uniform | Diverse, creative, unpredictable |
| T → 0 | Approaches [[Greedy Decoding]] | Fully deterministic |
| T → ∞ | Approaches uniform random sampling | Completely random |

## Intuition

Think of temperature like the literal temperature of a gas:
- Cold (low T) → molecules cluster tightly → model clusters around its top choices
- Hot (high T) → molecules spread out → model spreads probability across more tokens

## Typical values

- **Creative writing:** T = 0.8–1.2
- **Factual Q&A:** T = 0.2–0.5
- **Code generation:** T = 0.0–0.2 (near-greedy)

## Related

- [[Greedy Decoding]]
- [[Top-k Sampling]]
- [[Softmax]]
- [[Logits]]
