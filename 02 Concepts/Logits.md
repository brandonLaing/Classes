---
tags: [fundamentals, architecture]
type: concept
courses: [CS490]
---
# Logits

Logits are the raw, unnormalized output scores produced by the final linear layer of an LLM before any probability conversion. In a language model, there is one logit per vocabulary token per position in the sequence.

## Shape

```
Logits: [batch_size, sequence_length, vocab_size]
```

For GPT-2 Small: `[batch_size, seq_len, 50257]`

## From logits to probabilities

Logits are converted to a probability distribution over the [[Vocabulary]] by applying [[Softmax]]:

```
P(token) = Softmax(logits)
         = exp(logit_i) / Σ exp(logit_j)
```

Each probability reflects how likely the model thinks that token is the correct next token.

## In text generation

During generation, only the logits for the **last position** are used:

```python
last_logits = logits[:, -1, :]        # shape: [batch, vocab_size]
probs = softmax(last_logits)
next_token = argmax(probs)            # greedy decoding
```

## Why "logits" and not just "scores"

The term comes from the **log-odds** (logarithm of odds ratio) in statistics. In modern ML it's used loosely to mean "raw pre-softmax scores," but the intuition is the same: large positive logit = high probability; large negative logit = low probability.

## Related

- [[Softmax]]
- [[Vocabulary]]
- [[Next-Token Prediction]]
- [[GPT-2]]
- [[Transformer Block]]
