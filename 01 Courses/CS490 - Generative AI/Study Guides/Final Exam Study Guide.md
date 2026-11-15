---
type: study-guide
course: CS490
---

# CS 490 / CS 5590 — Final Exam Study Guide

---

## 1. LLM Foundations

**Pretraining** — self-supervised learning on massive unlabeled text. Goal: predict the next token. No human labels needed.

**Fine-tuning** — take a pretrained foundation model and continue training on a smaller, task-specific dataset.

**Foundation model** — the result of pretraining. General-purpose; can be fine-tuned into many specialized models.

**Self-supervised** — labels are generated from the data itself (next token = the label), not hand-annotated.

### LLMs vs Traditional ML

| LLMs | Traditional ML |
|---|---|
| Translation, summarization | Spam detection (label: spam/ham) |
| Q&A, code generation | Sentiment analysis (label: pos/neg) |
| Open-ended conversation | Topic classification (label: N categories) |
| Instruction following | Tabular prediction (structured features) |

Traditional ML requires hand-crafted features and labeled data. LLMs learn representations automatically from raw text.

> **Q: What is the training objective during pretraining, and why does it not require labeled data?**
> Next-token prediction. The "label" is simply the actual next token in the text — no human annotation needed.

---

## 2. Model Input Pipeline

```
Raw text
  ↓  Tokenization (BPE)
Token IDs       [21106, 318, 281, ...]
  ↓  Embedding lookup table
Token embeddings  [E₀, E₁, E₂, ...]
  ↓  + Positional embeddings
Context-aware input
  ↓  Transformer blocks (×N layers)
  ↓  Layer norm → linear projection
Logits          [score per vocab token]
  ↓  Softmax
Probability distribution
  ↓  Sample / greedy pick
Next token  →  append →  repeat
```

- **Embedding lookup** — each token ID maps to a learned vector in an embedding table (vocab_size × d_model)
- **Positional embeddings** — added to token embeddings so the model knows order; without them, the transformer sees an unordered set
- **Logits** — raw unnormalized scores; the final linear layer projects from d_model → vocab_size

> **Q: Why do we add positional embeddings?**
> Transformers process all tokens in parallel — there is no inherent notion of order. Without positional embeddings, "dog bites man" and "man bites dog" would produce identical representations.

---

## 3. Tokenization & Embeddings

**Token** — the smallest unit of text the model operates on. Can be a word, subword, character, or punctuation. GPT-2 uses ~50,257 tokens.

### Byte Pair Encoding (BPE)

1. Start with individual characters as the vocabulary
2. Count all adjacent symbol pairs in the corpus
3. Merge the most frequent pair into a new token
4. Repeat until vocabulary reaches target size (~50K)

**Key benefit:** handles any word — unknown words decompose into known subwords.

### Positional Embeddings

```
Final input = Token embedding + Positional embedding
```

Each position (0, 1, 2, ..., context_length-1) has its own learned embedding vector of the same dimension as the token embeddings.

> **Q: What problem does BPE solve that a pure word-level vocabulary cannot?**
> Out-of-vocabulary words. BPE represents any word as a sequence of known subword tokens. It also handles morphological variants ("play", "playing", "player") sharing the root "play" naturally.

---

## 4. Attention (QKV)

```
Attention(Q, K, V) = Softmax( Q × Kᵀ / √dₖ ) × V

Q = X × W_q     "What am I looking for?"
K = X × W_k     "What do I contain?"
V = X × W_v     "What do I pass forward?"
```

| Step | Operation | Purpose |
|---|---|---|
| 1 — Project | X × W_q/k/v | Create Q, K, V from each token embedding |
| 2 — Score | Q × Kᵀ | Score every (query, key) pair |
| 3 — Scale & Softmax | ÷ √dₖ then softmax | Stabilize gradients; normalize to weights summing to 1 |
| 4 — Aggregate | weights × V | Produce context-aware token representation |

**Why divide by √dₖ?** Dot products grow in magnitude as embedding dimension increases. Large values push softmax into near-zero gradient regions. Dividing by √dₖ keeps variance ≈ 1.

**Why softmax?** Converts raw scores into a probability distribution (0–1, sum to 1). The exponential amplifies differences — high scores get disproportionately more weight.

> **Q: If embedding size = 3 and we have 6 tokens, what are the output shapes?**
> With W_q/k/v of shape 3×2: Q = 6×2, K = 6×2, V = 6×2. Q × Kᵀ = 6×6 attention matrix. After softmax × V: 6×2 output (one context vector per token).

> **Q: Is the attention matrix symmetric?**
> No. "Dog attends to bites" and "bites attends to dog" are different relationships captured by different Q and K values.

---

## 5. Why Attention is Better Than RNNs

| | RNNs | Attention (Transformers) |
|---|---|---|
| Processing | Sequential (one token at a time) | Parallel (all tokens at once) |
| Parallelization | Cannot be parallelized | Fully parallelizable |
| Long-range dependencies | Decay through many steps (vanishing gradient) | Direct O(1) connection between any two tokens |
| Sequence complexity | O(n) | O(n²) — all pairs |
| Hidden state | Bottleneck: compresses all history into one vector | No bottleneck — each token attends directly to any other |

**Key insight:** In "The book that the professor recommended last year was difficult," "was" can directly attend to "book" in a single operation. An RNN would need to carry that information through every intermediate hidden state.

> **Q: What is the main computational tradeoff?**
> Attention is O(n²) in sequence length (all pairs computed). RNNs are O(n) but cannot be parallelized. In practice, attention's parallelism makes it faster on GPUs for typical sequence lengths.

---

## 6. Transformer Block (GPT)

```
Input x
  ↓
[Multi-Head Attention] + residual connection → x + Attention(x)
  ↓  Layer Norm
[Feed-Forward Network] + residual connection → x + FFN(x)
  ↓  Layer Norm
Output (passed to next block)
```

| Component | Role |
|---|---|
| Multi-Head Attention | Each token gathers context from all others; multiple heads capture different relationship types |
| Feed-Forward Network | Position-wise MLP applied independently to each token; adds non-linearity and capacity |
| Residual Connections | x + sublayer(x) — prevents vanishing gradients, lets gradients flow to early layers |
| Layer Normalization | Normalizes activations across feature dimension; stabilizes training |

### Causal Masking

GPT generates text left-to-right. During training the model sees the full sequence at once — but must not peek at future tokens. The causal mask sets attention scores for all future positions to **−∞** before softmax. After softmax, −∞ → 0 (zero attention weight on future tokens).

| | BERT (no mask) | GPT (causal mask) |
|---|---|---|
| Attention scope | All positions | Current + previous only |
| Use case | Understanding (classification) | Generation (text completion) |

---

## 7. Training & Overfitting

**Overfitting** — the model memorizes training data instead of learning generalizable patterns.

### Signs of Overfitting

- Training loss decreases while validation loss stops decreasing or rises
- Large gap between training and validation accuracy
- Model fails on slightly rephrased versions of training examples
- Validation loss eventually exceeds training loss

### Solutions

- **Dropout** — randomly zero out activations during training
- **Weight decay** (L2 / AdamW) — penalizes large weights
- **More data** — harder to memorize with more examples
- **Early stopping** — stop when validation loss starts increasing
- **Smaller model** — fewer parameters = less capacity to memorize
- **Layer freezing** — freeze lower layers during fine-tuning

> **Q: What does overfitting look like on a loss curve?**
> X-axis: training steps. Y-axis: loss. Training loss decreases steadily. Validation loss decreases then flattens and rises. The point where validation loss stops falling is where overfitting begins.

---

## 8. Generation & Decoding

```
1. Feed current sequence → model
2. Get logits (one score per vocab token)
3. Apply softmax → probability distribution
4. Select next token using a decoding strategy
5. Append token to sequence
6. Repeat until <endoftext> or max length
```

| Strategy | How it works | Result |
|---|---|---|
| **Greedy** | Always pick highest-probability token | Deterministic, often repetitive |
| **Temperature scaling** | Divide logits by T before softmax. T<1 = sharper. T>1 = flatter. | Controls creativity vs. coherence |
| **Top-k sampling** | Only consider the k most likely tokens, renormalize, then sample | Avoids unlikely tokens while preserving diversity |

> **Q: Temperature → 0 vs temperature = 2.0?**
> → 0: distribution becomes extremely sharp — equivalent to greedy decoding.
> = 2.0: distribution flattens — more random, creative, potentially incoherent output.

---

## 9. Evaluation

Open-ended generation can't use exact-match accuracy — there are many valid ways to express the same answer.

| Method | How it works | Weakness |
|---|---|---|
| **BLEU** | N-gram overlap (precision-focused) | Misses paraphrases; doesn't capture meaning |
| **ROUGE** | N-gram overlap (recall-focused) | Same surface-form limitation |
| **BERTScore** | BERT embeddings for semantic similarity | More expensive; still imperfect |
| **LLM-as-Judge** | Stronger LLM scores responses 0–100 | Can inherit judge model's biases |

**LLM-as-Judge (AlpacaEval-style):** Prompt a stronger model (e.g., Llama 3 via Ollama): "Here is the instruction, the correct answer, and the model's response. Rate the response 0–100." Aggregate scores across the test set.

---

## 10. RAG

```
User query
  ↓  Retrieve
Find relevant documents from a knowledge base
  ↓  Augment
Inject retrieved context into the prompt:
"Given the following documents: [...], answer: [query]"
  ↓  Generate
LLM produces a response grounded in retrieved context
```

### Why RAG?

- **Knowledge cutoff** — LLMs don't know events after their training date
- **Grounding** — reduces hallucination with retrieved facts
- **Domain specificity** — access internal documents not in training data
- **Citability** — retrieved chunks can be shown to the user as sources
- **Cheaper than retraining** — update the knowledge base, not the model weights

### When to use RAG

- Information changes frequently (news, product docs, policies)
- Domain knowledge the model wasn't trained on
- Need to cite sources
- Hallucination is a concern

> **Q: What problem does RAG solve that fine-tuning cannot?**
> Dynamic, updatable knowledge. Fine-tuning bakes knowledge into weights at training time. RAG's knowledge base can be updated instantly with no retraining required.

---

## 11. Agents vs RAG

| | RAG | Agent |
|---|---|---|
| Steps | Single-step retrieval | Multi-step, dynamic reasoning loop |
| Decision-making | Passive — retrieves then generates | Active — plans, acts, adapts |
| Tools | Retrieval only | Many tools (search, calculator, APIs, code runner) |
| Best for | Q&A over a knowledge base | Complex multi-step tasks |

### Agent loop (ReAct pattern)

```
Thought: I need to find today's weather in Kansas City.
Action: search("Kansas City weather today")
Observation: "73°F, partly cloudy"
Thought: Now I can answer the question.
Final answer: It's 73°F and partly cloudy in KC today.
```

> **Q: Give one RAG use case and one agent use case.**
> RAG: "What does our refund policy say?" — single retrieval, one step.
> Agent: "Book me a flight, check my calendar for conflicts, and message my manager" — multiple tools, sequential decisions.

---

## 12. Retrieval Methods

| Method | How it works | Best for | Weakness |
|---|---|---|---|
| **BM25** | Keyword-based TF-IDF variant | Exact keyword matches, technical queries | Misses synonyms and paraphrases |
| **Semantic search** | Embed query + docs; find highest cosine similarity | Meaning-based queries, paraphrases | Can miss exact terms |
| **Hybrid** | Combine BM25 + semantic scores | Most real-world scenarios | More complex to implement |

**Example:** Query: "heart attack symptoms"
- BM25 finds documents containing "heart attack" and "symptoms" exactly
- Semantic search also finds documents about "myocardial infarction warning signs"
- Hybrid retrieves both

> **Q: Why would BM25 fail on "myocardial infarction" when searching "heart attack"?**
> BM25 is keyword-matching — it looks for the exact terms "heart" and "attack." A document using "myocardial infarction" contains neither, so BM25 scores it low even though it's semantically identical.

---

## 13. Fine-Tuning Types

| | Classification Fine-Tuning | Instruction Fine-Tuning |
|---|---|---|
| Training data | (text, label) pairs | (instruction, response) pairs |
| Output | One of N fixed labels | Free-form generated text |
| Model head | Replaced with linear classifier | Language model head kept |
| Loss | Cross-entropy on label | Cross-entropy on response tokens only |
| Masking | N/A | Instruction tokens masked with -100 |
| Example | Spam detection | General assistant, Q&A |

**Why mask instruction tokens with -100?**
We only want the model to learn to generate good responses, not reproduce the instruction it already saw. Setting instruction positions to -100 (PyTorch's `ignore_index`) causes the loss function to skip those positions entirely.

---

## 14. LoRA (Parameter-Efficient Fine-Tuning)

```
W' = W + B × A

W  = original frozen weight matrix (d × d)
B  = trainable low-rank matrix (d × r)
A  = trainable low-rank matrix (r × d)
r  = rank (small: 4, 8, 16, 64)

Parameters: d² frozen → 2×d×r trainable
If d=1024, r=8: 1,048,576 → 16,384 params (99% reduction)
```

### Benefits

- **Efficiency** — 10–100× fewer trainable parameters; much less memory and compute
- **Merge/unmerge** — add B×A into W at inference for zero overhead, or keep separate to switch tasks
- **Multiple adapters** — different LoRA adapters for different tasks on the same base model
- **Same performance** — often matches full fine-tuning quality

> **Q: Why does LoRA work?**
> The hypothesis is that weight updates during fine-tuning have intrinsically low rank — the change needed to adapt to a task lies in a low-dimensional subspace of the full parameter space. A rank-8 matrix can represent these adjustments efficiently.

---

## 15. Data & Sampling

### Sliding Window Sampling

```
Text: [T₁ T₂ T₃ T₄ T₅ T₆ T₇ T₈ T₉ ...]
Context length = 4, Stride = 1:
  Sample 1: [T₁ T₂ T₃ T₄]
  Sample 2: [T₂ T₃ T₄ T₅]   ← maximum overlap

Context length = 4, Stride = 4:
  Sample 1: [T₁ T₂ T₃ T₄]
  Sample 2: [T₅ T₆ T₇ T₈]   ← no overlap
```

| Stride | Overlap | Samples | Redundancy |
|---|---|---|---|
| Stride = 1 | Maximum | Most | Highest — same tokens seen many times |
| Stride = context_length | None | Fewest | Lowest — each token seen once |

> **Q: 1,000 tokens, context length 100 — how many samples with stride 1 vs stride 100?**
> Stride = 1: ~900 samples. Stride = 100: 10 samples. Stride = 1 gives far more examples but they're highly redundant.

---

## 16. Multi-Head Attention

```
MultiHead(Q, K, V) = Concat(head₁, head₂, ..., headₕ) × W_o

Each headᵢ = Attention(Q × W_qᵢ, K × W_kᵢ, V × W_vᵢ)
```

Each head has its **own** W_q, W_k, W_v — learned independently. Same input X, different projections → different patterns captured.

### Why multiple heads?

A single attention operation can only capture one type of relationship at a time. Language has many simultaneous relationship types:
- Which token does this pronoun refer to?
- What verb does this subject belong to?
- What modifies this noun?
- Where are the clause boundaries?
- What are the long-range topic dependencies?

### Key points

- All H heads run **in parallel** — no extra latency
- Each head operates on d_model / H dimensions (e.g., 768 / 12 = 64 per head in GPT-2 small)
- All head outputs concatenated → linear projection W_o back to d_model
- Specialization **emerges from training**, not explicit assignment

> **Q: Where do different heads get their "different perspectives"?**
> No task assignment — each head has its own randomly initialized W_q, W_k, W_v. During training it learns whatever pattern minimizes the loss. Specialization emerges because it's useful for prediction.

---

*Good luck on the exam!*
