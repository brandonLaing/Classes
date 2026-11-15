---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Value (Attention)

The **Value** is one of three learned vector projections used in [[Self-Attention]]. It represents the actual information a token *passes forward* when it is selected by the attention mechanism.

## In context

```
V = W_v × X
```

Where **X** is the token's input embedding and **W_v** is a weight matrix learned during training.

## Role in attention

After [[Attention Weights]] are computed (via scaled dot-product + [[Softmax]]), the output for each token is a weighted sum of all value vectors:

```
Output = Attention weights × V
```

Tokens with higher attention weights contribute more of their value to the output. The value carries the *content* — what information actually flows through the network.

## The search analogy

| Attention concept | Search analogy |
|---|---|
| [[Query (Attention)\|Query]] | Your search request |
| [[Key (Attention)\|Key]] | Document index entries / titles |
| **Value** | Actual document contents |

## Related

- [[Self-Attention]]
- [[Query (Attention)]]
- [[Key (Attention)]]
- [[Attention Weights]]
- [[Scaled Dot-Product Attention]]
