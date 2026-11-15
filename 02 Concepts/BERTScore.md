---
tags: [application, fundamentals]
type: concept
courses: [CS490]
---
# BERTScore

BERTScore is an automatic evaluation metric that measures the **semantic similarity** between a generated text and a reference text using contextual embeddings from BERT (or similar models). Unlike [[BLEU]] and [[ROUGE]], it captures *meaning* rather than surface word overlap.

## How it works

1. Encode the generated text and reference text using a pretrained encoder (e.g., BERT)
2. For each token in the generated text, find the most similar token in the reference (by cosine similarity of embeddings)
3. Compute precision, recall, and F1 based on these similarity scores

## Key advantage over BLEU/ROUGE

A paraphrase can score near 0 on BLEU/ROUGE (no shared words) but near 1.0 on BERTScore (same meaning, different words):

| Metric | "The automobile drove quickly" vs "The car moved fast" |
|---|---|
| BLEU / ROUGE | Low (only "the" overlaps) |
| BERTScore | High (semantically very similar) |

## Limitations

- More expensive to compute than lexical metrics
- Scores are less interpretable (no simple "n-gram" intuition)
- Performance depends on the quality of the underlying encoder model

## When to use

Best when you need semantic fidelity — **summarization**, **paraphrase detection**, **translation** — where paraphrasing is acceptable and meaning matters more than exact wording.

## Related

- [[BLEU]]
- [[ROUGE]]
- [[LLM-as-a-Judge]]
- [[Contextual Embeddings]]
