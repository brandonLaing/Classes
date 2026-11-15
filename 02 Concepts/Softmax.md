---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Softmax

Softmax is a mathematical function that converts a vector of raw scores (logits) into a probability distribution — values that are all positive and sum to 1.

## Formula

For a vector of scores z = [z₁, z₂, …, z_n]:

```
Softmax(zᵢ) = exp(zᵢ) / Σ exp(zⱼ)
```

## Properties

- All outputs are in the range (0, 1)
- All outputs sum to 1
- The largest input gets the largest output (relative ordering is preserved)
- Very large differences in input scores make outputs "sharp" (near 0 or 1)
- Very small differences make outputs "flat" (near uniform distribution)

## Uses in LLMs

**In [[Self-Attention]]:**
Converts [[Attention Scores]] into [[Attention Weights]]:
```
Attention weights = Softmax( QKᵀ / √d_k )
```

**At model output:**
Converts the final hidden state into a probability distribution over the [[Vocabulary]] — each token gets a probability, and the model either samples or argmax-selects the next token.

## Related

- [[Self-Attention]]
- [[Attention Scores]]
- [[Attention Weights]]
- [[Scaled Dot-Product Attention]]
- [[Next-Token Prediction]]
