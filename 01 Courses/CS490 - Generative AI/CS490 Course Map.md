---
tags: [moc]
type: moc
course: CS490
---
# CS 490 / CS 5590 — Generative AI (UMKC)
## Course Map of Content

> This note is the master index for the vault. Use it to navigate between lectures and concept categories.

---

## Lectures

| # | Topic | Key Concepts |
|---|---|---|
| 1 | [[1. Introduction\|Introduction to Generative AI & LLMs]] | LLMs, Foundation Models, Training, Applications |
| 2 | [[2. Tokenization & Embeddings\|Tokenization & Embeddings]] | Tokens, BPE, Embeddings, Positional Embeddings |
| 3 | [[3. Attention Mechanism\|Attention Mechanism & Transformers]] | Self-Attention, Q/K/V, Causal Masking, Multi-Head Attention, Transformer Block |
| 4 | [[4. Build GPT-style LLM\|Build GPT-Style LLM]] | GPT-2, LayerNorm, GELU, Residuals, Dropout, Logits, Text Generation |
| 5 | [[5. Pretraining & Evaluation\|Pretraining & Evaluation]] | Pretraining, Training Loop, Cross-Entropy Loss, AdamW, Decoding Strategies, BLEU, ROUGE, BERTScore, LLM-as-a-Judge |
| 6 | [[6. Finetuning for Classification\|Finetuning for Classification]] | Classification Fine-Tuning, Classification Head, Layer Freezing, Class Imbalance, Precision, Recall, F1 |
| 7 | [[7. Finetuning to Follow Instructions\|Finetuning to Follow Instructions]] | Instruction Fine-Tuning, Instruction Dataset, Alpaca Prompt Style, collate_fn, Padding, LLM-as-Judge |
| 8 | [[8. Implementing LoRA\|Implementing LoRA]] | LoRA, QLoRA, PEFT, Low-Rank Decomposition, Rank, Alpha, Merge vs. Unmerge |
| 9 | [[9. RAG & Agents\|RAG & Agents]] | RAG, BM25, Semantic Search, Hybrid Search, Chunking, Reranking, Vector Database, Hallucination, AI Agent, ReAct, Reflexion |

---

## Concepts by Category

### Fundamentals
- [[Language Model]]
- [[Large Language Model]]
- [[Generative AI]]
- [[Token]]
- [[Tokenization]]
- [[Embeddings]]
- [[Foundation Model]]
- [[Autoregressive Language Model]]
- [[Masked Language Model]]
- [[Next-Token Prediction]]
- [[Self-Supervised Learning]]
- [[Scale]]

### Model Architectures & Specific Models
- [[Attention]]
- [[Transformer]]
- [[GPT-2]]
- [[GELU]]
- [[Dropout]]
- [[Logits]]
- [[Classification Head]]
- [[Self-Attention]]
- [[Multi-Head Attention]]
- [[Scaled Dot-Product Attention]]
- [[Transformer Block]]
- [[Feed-Forward Network]]
- [[Residual Connections]]
- [[Layer Normalization]]
- [[GPT]]
- [[GPT-4]]
- [[BERT]]
- [[T5]]
- [[BloombergGPT]]

### Training
- [[Self-Supervised Learning]]
- [[Pretraining]]
- [[Fine-Tuning]]
- [[Instruction Fine-Tuning]]
- [[Classification Fine-Tuning]]
- [[Layer Freezing]]
- [[PEFT]]
- [[LoRA]]
- [[QLoRA]]
- [[Low-Rank Decomposition]]
- [[Next-Token Prediction]]
- [[Scale]]
- [[Sliding Window Sampling]]
- [[Causal Masking]]
- [[Cross-Entropy Loss]]
- [[Training Loop]]
- [[Backpropagation]]
- [[AdamW]]
- [[Overfitting]]
- [[Dropout]]

### Traditional ML (for contrast)
- [[Supervised Learning]]
- [[Feature Engineering]]
- [[Bag-of-Words]]
- [[Naive Bayes]]
- [[SVM]]

### Decoding & Generation
- [[Greedy Decoding]]
- [[Temperature Scaling]]
- [[Top-k Sampling]]

### Evaluation
- [[BLEU]]
- [[ROUGE]]
- [[BERTScore]]
- [[LLM-as-a-Judge]]
- [[Precision]]
- [[Recall]]
- [[F1 Score]]
- [[Confusion Matrix]]
- [[Class Imbalance]]

### Applications & Engineering
- [[AI Engineer]]
- [[Retrieval-Augmented Generation]]
- [[BM25]]
- [[Semantic Search]]
- [[Hybrid Search]]
- [[Vector Database]]
- [[Chunking]]
- [[Reranking]]
- [[Hallucination]]
- [[AI Agent]]
- [[ReAct]]
- [[Reflexion]]

---

## Concepts by Lecture

### Lecture 1 — Introduction
[[Language Model]] · [[Large Language Model]] · [[Generative AI]] · [[Foundation Model]] · [[Autoregressive Language Model]] · [[Masked Language Model]] · [[Self-Supervised Learning]] · [[Next-Token Prediction]] · [[Fine-Tuning]] · [[Instruction Fine-Tuning]] · [[Classification Fine-Tuning]] · [[Scale]] · [[Attention]] · [[GPT]] · [[GPT-4]] · [[BERT]] · [[T5]] · [[BloombergGPT]] · [[Supervised Learning]] · [[Feature Engineering]] · [[Bag-of-Words]] · [[Naive Bayes]] · [[SVM]] · [[AI Engineer]] · [[Retrieval-Augmented Generation]] · [[Token]] · [[Tokenization]]

### Lecture 2 — Tokenization & Embeddings
[[Token]] · [[Tokenization]] · [[Vocabulary]] · [[Token ID]] · [[Special Tokens]] · [[BPE]] · [[Embeddings]] · [[Word2Vec]] · [[GloVe]] · [[Contextual Embeddings]] · [[Positional Embeddings]] · [[Sliding Window Sampling]]

### Lecture 3 — Attention Mechanism & Transformers
[[Attention]] · [[Self-Attention]] · [[Query (Attention)]] · [[Key (Attention)]] · [[Value (Attention)]] · [[Attention Scores]] · [[Attention Weights]] · [[Softmax]] · [[Scaled Dot-Product Attention]] · [[Causal Masking]] · [[Multi-Head Attention]] · [[Transformer Block]] · [[Feed-Forward Network]] · [[Residual Connections]] · [[Layer Normalization]]

### Lecture 4 — Build GPT-Style LLM
[[GPT-2]] · [[Transformer]] · [[Transformer Block]] · [[Layer Normalization]] · [[GELU]] · [[Feed-Forward Network]] · [[Residual Connections]] · [[Dropout]] · [[Logits]] · [[Softmax]] · [[Embeddings]] · [[Positional Embeddings]]

### Lecture 5 — Pretraining & Evaluation
[[Pretraining]] · [[Cross-Entropy Loss]] · [[Training Loop]] · [[Backpropagation]] · [[AdamW]] · [[Overfitting]] · [[Greedy Decoding]] · [[Temperature Scaling]] · [[Top-k Sampling]] · [[BLEU]] · [[ROUGE]] · [[BERTScore]] · [[LLM-as-a-Judge]]

### Lecture 6 — Finetuning for Classification
[[Classification Fine-Tuning]] · [[Fine-Tuning]] · [[Classification Head]] · [[Layer Freezing]] · [[Class Imbalance]] · [[Precision]] · [[Recall]] · [[F1 Score]] · [[Confusion Matrix]] · [[Cross-Entropy Loss]] · [[AdamW]] · [[Overfitting]] · [[GPT-2]]

### Lecture 7 — Finetuning to Follow Instructions
[[Instruction Fine-Tuning]] · [[Instruction Dataset]] · [[Alpaca Prompt Style]] · [[Fine-Tuning]] · [[Cross-Entropy Loss]] · [[LLM-as-a-Judge]] · [[Ollama]] · [[GPT-2]]

### Lecture 8 — Implementing LoRA
[[LoRA]] · [[QLoRA]] · [[PEFT]] · [[Low-Rank Decomposition]] · [[Layer Freezing]] · [[Fine-Tuning]] · [[Multi-Head Attention]] · [[Feed-Forward Network]]

### Lecture 9 — RAG & Agents
[[Retrieval-Augmented Generation]] · [[BM25]] · [[Semantic Search]] · [[Hybrid Search]] · [[Vector Database]] · [[Chunking]] · [[Reranking]] · [[Hallucination]] · [[AI Agent]] · [[ReAct]] · [[Reflexion]]
