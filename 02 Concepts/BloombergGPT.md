---
tags: [model]
type: concept
courses: [CS490]
---
# BloombergGPT

BloombergGPT is a large language model developed by Bloomberg (2023), trained specifically on a massive corpus of financial data alongside general text. It is a prominent example of domain-specific LLM training.

## Why it was built

General-purpose models like [[GPT-4]] perform well broadly but can underperform on highly specialized domains. Bloomberg trained their own model to achieve better performance on finance-specific tasks.

## Training data

- ~363 billion tokens of financial text (Bloomberg's proprietary data, financial news, filings, etc.)
- ~345 billion tokens of general text
- Total: ~700B tokens

## Performance

BloombergGPT outperformed similarly-sized general models on financial NLP tasks:
- Sentiment analysis of financial news
- Named entity recognition in financial documents
- Financial question answering

## Key takeaway

Demonstrates the tradeoff between generality and domain specialization. For high-stakes domains with unique vocabulary and reasoning patterns, custom training (or aggressive [[Fine-Tuning]]) can meaningfully outperform general models.

## Related

- [[Foundation Model]]
- [[Fine-Tuning]]
- [[Scale]]
- [[GPT]]
