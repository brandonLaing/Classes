---
tags: [architecture, training]
type: concept
courses: [CS490]
---
# Causal Masking

Causal masking (also called **causal attention** or **autoregressive masking**) prevents a token from attending to future tokens during [[Self-Attention]]. It enforces left-to-right information flow and is required for [[Autoregressive Language Model|autoregressive]] generation.

## Why it's needed

GPT-style models are trained via [[Next-Token Prediction]]: given a context, predict the next token. If the model could see future tokens during training, it would simply copy them instead of learning to predict — the training objective would become trivial and the model would learn nothing useful.

**Without masking:** "I love machine" can see "learning" → trivial task
**With masking:** "I love machine" cannot see "learning" → model must actually predict it

## How it works

Before applying [[Softmax]], all attention scores for future positions are set to **−∞**:

```
After Softmax: exp(−∞) / total ≈ 0
```

Future tokens get attention weight 0 — they contribute nothing to the output. This produces a triangular attention pattern where each token can only see itself and earlier tokens.

## Causal vs. bidirectional attention

| | Causal Attention | Bidirectional Attention |
|---|---|---|
| Attends to | Past + self | All positions |
| Used in | GPT, autoregressive LLMs | BERT, encoder models |
| Future tokens visible? | No | Yes |
| Good for | Text generation | Classification, understanding |

## Related

- [[Self-Attention]]
- [[Attention Scores]]
- [[Autoregressive Language Model]]
- [[Next-Token Prediction]]
- [[Masked Language Model]]
