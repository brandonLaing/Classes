---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Query (Attention)

The **Query** is one of three learned vector projections used in [[Self-Attention]]. It represents what a token is *looking for* from the rest of the sequence.

## In context

```
Q = W_q × X
```

Where **X** is the token's input embedding and **W_q** is a weight matrix learned during training.

## The search analogy

| Attention concept | Search analogy |
|---|---|
| **Query** | Your search request |
| [[Key (Attention)\|Key]] | Document index entries / titles |
| [[Value (Attention)\|Value]] | Actual document contents |

The query is compared against all keys in the sequence using a dot product:

```
Attention scores = Q × Kᵀ
```

High dot product → the query and key are well-aligned → the query token should attend to that key token.

## Related

- [[Self-Attention]]
- [[Key (Attention)]]
- [[Value (Attention)]]
- [[Attention Scores]]
- [[Scaled Dot-Product Attention]]
