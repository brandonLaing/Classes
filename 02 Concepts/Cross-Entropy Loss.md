---
tags: [training, fundamentals]
type: concept
courses: [CS490]
---
# Cross-Entropy Loss

Cross-entropy loss is the standard loss function for language model training. It measures how far the model's predicted probability distribution over the [[Vocabulary]] is from the true target token.

## Formula

```
Loss = -log( P(correct token) )
```

- If the model assigns probability 0.9 to the correct token → loss ≈ 0.1 (low, good)
- If the model assigns probability 0.001 → loss ≈ 6.9 (high, bad)

## Why log probabilities?

1. **Numerical stability** — probabilities near 0 become very small floating point numbers; log keeps them manageable
2. **Efficiency** — multiplying many probabilities (which would underflow to 0) becomes adding log-probabilities
3. **Convexity** — log loss is well-behaved for gradient-based optimization

## In practice (LLM training)

For a sequence of N tokens, the average cross-entropy loss is computed across all positions:

```
Loss = -(1/N) × Σ log P(target_token_i | context_i)
```

The model is trained to **minimize** this average loss — which means it must assign higher probabilities to the correct next tokens.

## Connection to perplexity

**Perplexity** is a common LLM evaluation metric derived from cross-entropy loss:

```
Perplexity = exp(average cross-entropy loss)
```

Lower perplexity = better model. A perplexity of 1 means the model perfectly predicts every token.

## Related

- [[Training Loop]]
- [[Backpropagation]]
- [[Next-Token Prediction]]
- [[Softmax]]
- [[Logits]]
