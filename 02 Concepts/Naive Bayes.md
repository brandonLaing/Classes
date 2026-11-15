---
tags: [traditional-ml, model]
type: concept
courses: [CS490]
---
# Naive Bayes

Naive Bayes is a classical [[Supervised Learning]] classifier based on Bayes' theorem. It predicts the most probable class given a set of features, assuming all features are **conditionally independent** — the "naive" assumption.

## How it works

Given input features (e.g., words in an email), Naive Bayes calculates:

```
P(class | features) ∝ P(class) × P(feature_1 | class) × P(feature_2 | class) × ...
```

The class with the highest posterior probability wins.

## Common use cases

- **Spam filtering** — classifying emails as spam or not spam
- **Sentiment analysis** — positive vs. negative reviews
- **Document categorization**

## Why "naive"?

Real-world features are rarely independent (e.g., the words "New" and "York" are correlated), but the independence assumption simplifies computation enormously and still works surprisingly well in practice.

## Limitations compared to LLMs

- Requires [[Feature Engineering]] (bag-of-words, TF-IDF)
- No understanding of word order or context
- Can't transfer to new tasks without retraining

## Related

- [[Supervised Learning]]
- [[SVM]]
- [[Feature Engineering]]
- [[Bag-of-Words]]
