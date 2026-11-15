---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Key (Attention)

The **Key** is one of three learned vector projections used in [[Self-Attention]]. It represents what information a token *contains* or *offers* to other tokens.

## In context

```
K = W_k × X
```

Where **X** is the token's input embedding and **W_k** is a weight matrix learned during training.

## Role in attention

Keys are compared against queries via dot product to produce [[Attention Scores]]:

```
Attention scores = Q × Kᵀ
```

A high dot product between a query and a key means those two tokens are highly relevant to each other. The key acts as an "index entry" — it summarizes what the token has to offer.

## The search analogy

| Attention concept | Search analogy |
|---|---|
| [[Query (Attention)\|Query]] | Your search request |
| **Key** | Document index entries / titles |
| [[Value (Attention)\|Value]] | Actual document contents |

## Related

- [[Self-Attention]]
- [[Query (Attention)]]
- [[Value (Attention)]]
- [[Attention Scores]]
- [[Scaled Dot-Product Attention]]
