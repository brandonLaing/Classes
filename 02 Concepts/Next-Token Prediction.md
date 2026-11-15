---
tags: [training, fundamentals]
type: concept
courses: [CS490]
---
# Next-Token Prediction

Next-token prediction is the training objective used by [[Autoregressive Language Model|autoregressive language models]]. Given a sequence of tokens, the model learns to predict the most probable next [[Token]].

## How it works

At each step, the model sees all previous tokens and outputs a probability distribution over its entire vocabulary. The highest-probability token is selected (or sampled) as the next output.

```
Input:  "The cat sat on the"
Output: probability distribution → "mat" (high), "floor" (medium), "dog" (low), ...
```

## Why it's powerful

By training on billions of examples of next-token prediction, the model implicitly learns:
- Grammar and syntax
- World knowledge
- Reasoning patterns
- Code structure
- Conversational style

All from a single simple objective.

## Relationship to generation

At inference time, next-token prediction is applied *repeatedly* — each predicted token is appended to the context, and the model predicts the next one. This is how LLMs generate full paragraphs.

## Related

- [[Autoregressive Language Model]]
- [[Self-Supervised Learning]]
- [[Token]]
- [[GPT]]
