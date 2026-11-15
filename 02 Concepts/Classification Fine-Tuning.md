---
tags: [training]
type: concept
courses: [CS490]
---
# Classification Fine-Tuning

Classification fine-tuning adapts a pretrained [[Foundation Model]] to categorize inputs into predefined class labels. The model's text-generation output head is replaced with a **[[Classification Head]]** that maps the hidden representation to a fixed number of classes.

## How it differs from instruction fine-tuning

| | [[Instruction Fine-Tuning]] | Classification Fine-Tuning |
|---|---|---|
| Training data | (instruction, response) pairs | (text, label) pairs |
| Output | Free-form text | Discrete class label |
| Goal | Broad versatility | Precise categorization |
| Examples | Translation, Q&A, summarization | Spam, sentiment, topic classification |

## The process

1. **Load pretrained weights** — start from a strong foundation (e.g., [[GPT-2]])
2. **Replace output head** — swap `nn.Linear(768, 50257)` for `nn.Linear(768, num_classes)`
3. **Freeze lower layers** — preserve general language knowledge via [[Layer Freezing]]
4. **Train unfrozen layers** — update the classification head + top transformer block(s)
5. **Use last token's logits** — the last position has attended to the full input via [[Causal Masking|causal attention]]

## Key design choice: last token

For classification, only the output at the **last token position** is used for the prediction:

```python
logits = model(input_ids)[:, -1, :]   # [batch_size, num_classes]
```

This works because causal attention means each token aggregates information from all tokens before it — the last token has seen the entire input.

## Loss and training

- **Loss:** [[Cross-Entropy Loss]] between predicted class logits and true label
- **Optimizer:** [[AdamW]]
- **Accuracy:** `argmax(logits) == true_label`

## Example result

Fine-tuning [[GPT-2]] Small on a balanced 1,494-message SMS spam dataset (70/10/20 split) achieves ~97.5% validation accuracy in 5 epochs, with no sign of [[Overfitting]].

## Related

- [[Fine-Tuning]]
- [[Instruction Fine-Tuning]]
- [[Classification Head]]
- [[Layer Freezing]]
- [[Foundation Model]]
- [[GPT-2]]
- [[Cross-Entropy Loss]]
