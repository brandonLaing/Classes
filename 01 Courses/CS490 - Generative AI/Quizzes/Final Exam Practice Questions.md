---
type: note
course: CS490
---

# Final Exam Practice Questions

---

## Topic 1: LLM Foundations

**Question 1**
What distinguishes pretraining from fine-tuning?
- Pretraining adapts a model to a specific task; fine-tuning learns from raw text
- Pretraining learns general representations from massive unlabeled text; fine-tuning adapts those for a specific task
- Pretraining requires labeled examples while fine-tuning uses self-supervised objectives
- Pretraining and fine-tuning use the same objective but on different datasets

<details>
<summary>Answer</summary>
Pretraining learns general representations from massive unlabeled text; fine-tuning adapts those for a specific task
</details>

---

**Question 2**
A company wants to build a model that classifies customer support tickets into categories. How does this differ from what an LLM does during pretraining?
- There is no difference — both require labeled categories and a fixed output space
- Pretraining uses labeled categories; the classifier learns to predict the next token
- Both approaches learn a fixed number of output labels from self-supervised data
- The ticket classifier maps inputs to a fixed set of labels; pretraining predicts the next token in open-ended text

<details>
<summary>Answer</summary>
The ticket classifier maps inputs to a fixed set of labels; pretraining predicts the next token in open-ended text
</details>

---

**Question 3**
Why is pretraining considered "self-supervised" rather than "unsupervised"?
- Because the labels (next tokens) are derived from the data itself, requiring no human annotation
- Because human annotators review every model prediction before training continues
- Because the model learns from reinforcement signals provided by end users
- Because feature engineering is used to create structured inputs for each example

<details>
<summary>Answer</summary>
Because the labels (next tokens) are derived from the data itself, requiring no human annotation
</details>

---

## Topic 2: Model Input Pipeline

**Question 4**
A raw sentence is passed to an LLM. Which correctly orders the first three steps?
- Embeddings → token IDs → softmax
- Token IDs → softmax → positional embeddings
- Tokenization → token ID lookup → embedding lookup
- Softmax → tokenization → positional embeddings

<details>
<summary>Answer</summary>
Tokenization → token ID lookup → embedding lookup
</details>

---

**Question 5**
The final layer of a transformer produces a vector of size 50,257. What does this vector represent?
- A score for each token in the vocabulary — the unnormalized probability of being the next token
- The normalized probability distribution after softmax is applied to the hidden states
- The positional embedding for the last token in the input sequence
- The combined attention weights summed across all transformer layers

<details>
<summary>Answer</summary>
A score for each token in the vocabulary — the unnormalized probability of being the next token
</details>

---

**Question 6**
After logits are produced, softmax is applied. What does the output represent?
- The index of the most likely next token in the vocabulary
- Raw similarity scores between the query and key matrices
- The gradient signal used to update the model weights during backpropagation
- A probability distribution over the entire vocabulary that sums to 1

<details>
<summary>Answer</summary>
A probability distribution over the entire vocabulary that sums to 1
</details>

---

## Topic 3: Tokenization & Embeddings

**Question 7**
A user types "uncharacteristically" — a word the model has never seen as a whole unit. How does BPE handle this?
- It maps the entire word to a single [UNK] token reserved for rare words
- It replaces the word with the most similar entry in its vocabulary
- It decomposes the word into known subword tokens such as "un", "character", "istic", "ally"
- It refuses to process the input and raises an out-of-vocabulary error

<details>
<summary>Answer</summary>
It decomposes the word into known subword tokens such as "un", "character", "istic", "ally"
</details>

---

**Question 8**
Without positional embeddings, how would a transformer treat "The dog bit the man" vs "The man bit the dog"?
- It would produce identical representations — it cannot distinguish token order without positional information
- It would assign different attention weights based on the syntactic role of each token
- It would swap the subject and object correctly by comparing surrounding context
- It would fail during tokenization because the sequences have conflicting parse trees

<details>
<summary>Answer</summary>
It would produce identical representations — it cannot distinguish token order without positional information
</details>

---

**Question 9**
What is the shape of the embedding lookup table in a model with a vocabulary of 50,257 tokens and an embedding dimension of 768?
- 768 × 768
- 50,257 × 1
- 50,257 × 768
- 768 × 50,257 × 12

<details>
<summary>Answer</summary>
50,257 × 768
</details>

---

## Topic 4: Attention (QKV)

**Question 10**
In the attention mechanism, what role does the Query vector play?
- It stores the content a token passes forward once it has been selected by other tokens
- It serves as the index entry that other tokens match against when computing scores
- It normalizes the dot product between key and value vectors to stabilize gradients
- It represents what the current token is "looking for" when attending to other positions

<details>
<summary>Answer</summary>
It represents what the current token is "looking for" when attending to other positions
</details>

---

**Question 11**
Why are raw attention scores divided by √dₖ before softmax is applied?
- To force every token to attend to exactly one other token in the sequence
- To prevent large dot products from pushing softmax into near-zero gradient regions
- To convert attention scores into probabilities without needing to apply softmax afterward
- To reduce the number of learnable parameters in the attention projection layers

<details>
<summary>Answer</summary>
To prevent large dot products from pushing softmax into near-zero gradient regions
</details>

---

**Question 12**
Given 6 tokens, embedding size 3, and W_q/k/v of shape 3×2, what is the shape of the attention score matrix before softmax?
- 3 × 3
- 6 × 2
- 6 × 6
- 2 × 6

<details>
<summary>Answer</summary>
6 × 6
</details>

---

**Question 13**
The word "it" in "The trophy didn't fit in the suitcase because it was too big" must resolve to either "trophy" or "suitcase." Which part of attention captures this?
- The positional embedding difference between "it" and the candidate nouns
- The attention scores between the query of "it" and the keys of "trophy" and "suitcase"
- The layer normalization step that scales token representations before the output
- The feed-forward network that processes each token independently after attention

<details>
<summary>Answer</summary>
The attention scores between the query of "it" and the keys of "trophy" and "suitcase"
</details>

---

## Topic 5: Attention vs RNNs

**Question 14**
A sequence has 1,000 tokens and an RNN must resolve a dependency between token 1 and token 1,000. What is the core problem?
- RNNs cannot process sequences longer than 512 tokens without truncating input
- RNNs require O(n²) memory to store hidden state pairs for all token combinations
- RNNs use a fixed-size hidden state that cannot expand to hold more representations
- Information about token 1 must survive 999 sequential hidden state updates, risking vanishing gradients

<details>
<summary>Answer</summary>
Information about token 1 must survive 999 sequential hidden state updates, risking vanishing gradients
</details>

---

**Question 15**
What is the main reason transformers train faster than RNNs on modern GPU hardware?
- Transformers process all tokens in parallel; RNNs must process tokens one at a time
- Transformers require fewer total parameters than equivalent RNN architectures
- Transformers use smaller batch sizes that fit more efficiently into GPU memory
- Transformers skip backpropagation through time by using attention instead of recurrence

<details>
<summary>Answer</summary>
Transformers process all tokens in parallel; RNNs must process tokens one at a time
</details>

---

**Question 16**
Attention has O(n²) complexity in sequence length. Why is this generally acceptable in practice?
- Sequences processed by real-world LLMs are always shorter than 100 tokens
- The O(n²) cost is eliminated by causal masking during autoregressive generation
- The parallelism of attention on GPUs outweighs the O(n²) cost for typical sequence lengths
- Causal masking reduces the effective number of attended token pairs by half

<details>
<summary>Answer</summary>
The parallelism of attention on GPUs outweighs the O(n²) cost for typical sequence lengths
</details>

---

## Topic 6: Transformer Block (GPT)

**Question 17**
A transformer block adds `x + sublayer(x)`. What is the primary purpose of this residual connection?
- To provide a direct gradient path through many layers, preventing vanishing gradients during training
- To double the model's effective parameter count by combining two separate representations
- To allow the model to skip the attention sublayer entirely when it is not needed
- To normalize the activations across the feature dimension before the next sublayer

<details>
<summary>Answer</summary>
To provide a direct gradient path through many layers, preventing vanishing gradients during training
</details>

---

**Question 18**
During training on "the cat sat," when predicting "sat," which tokens can the model attend to?
- Only "cat" — the immediately preceding token
- All tokens including future ones in the full training sequence
- No tokens — the model predicts only from its own internal state
- "the" and "cat" only — causal masking blocks attention to the current and future positions

<details>
<summary>Answer</summary>
"the" and "cat" only — causal masking blocks attention to the current and future positions
</details>

---

**Question 19**
What is the role of the feed-forward network inside each transformer block?
- It computes attention scores between every pair of tokens in the sequence
- It applies a position-wise non-linear transformation to each token's representation independently
- It normalizes the token activations across the feature dimension before the attention layer
- It projects the final hidden state into vocabulary-sized logits for next-token prediction

<details>
<summary>Answer</summary>
It applies a position-wise non-linear transformation to each token's representation independently
</details>

---

## Topic 7: Training & Overfitting

**Question 20**
A model achieves 98% training accuracy and 61% validation accuracy. What does this indicate?
- The model is underfitting — it needs more parameters or longer training
- The validation set is too small to give a reliable accuracy estimate
- The model is overfitting — memorizing training examples rather than learning generalizable patterns
- The learning rate is too low, preventing the model from converging properly

<details>
<summary>Answer</summary>
The model is overfitting — memorizing training examples rather than learning generalizable patterns
</details>

---

**Question 21**
Validation loss falls for 10 epochs then rises while training loss keeps falling. What is the correct action?
- Increase the learning rate to help the model escape the plateau
- Use early stopping — save the epoch-10 checkpoint and halt training
- Add more layers to increase model capacity and drive validation loss back down
- Switch optimizers from AdamW to SGD to improve generalization performance

<details>
<summary>Answer</summary>
Use early stopping — save the epoch-10 checkpoint and halt training
</details>

---

**Question 22**
Dropout randomly zeroes out activations during training. Why does this reduce overfitting?
- It permanently reduces the total number of model parameters after each update
- It forces the model to train on a randomly selected subset of examples each step
- It increases the effective learning rate by removing the smallest gradient contributions
- It prevents reliance on any single neuron, encouraging more robust distributed representations

<details>
<summary>Answer</summary>
It prevents reliance on any single neuron, encouraging more robust distributed representations
</details>

---

## Topic 8: Generation & Decoding

**Question 23**
A language model generates the same repetitive phrase in a loop. Which decoding strategy is most likely in use?
- Greedy decoding — always selecting the single highest-probability token at each step
- Top-k sampling with k=50, limiting the candidate pool to the top 50 tokens
- Temperature scaling with T=2.0, which flattens the distribution and increases randomness
- Nucleus sampling with p=0.9, sampling from the top 90% of the probability mass

<details>
<summary>Answer</summary>
Greedy decoding — always selecting the single highest-probability token at each step
</details>

---

**Question 24**
A user sets temperature to 0.1 for generating creative fiction. What should they expect?
- More varied and surprising output as low-probability tokens become more accessible
- Highly repetitive, conservative output — the model strongly favors its highest-probability prediction
- Uniformly random token sampling across the entire vocabulary at each step
- Longer sequences because low temperature delays reaching the [EOS] token

<details>
<summary>Answer</summary>
Highly repetitive, conservative output — the model strongly favors its highest-probability prediction
</details>

---

**Question 25**
Top-k sampling with k=10 is applied before selecting the next token. What does this mean?
- The model generates 10 candidate sequences and selects the highest-probability one
- The model only considers input sequences up to 10 tokens long for this prediction
- The model restricts sampling to the 10 highest-probability tokens, renormalizes, then samples
- The model picks the 10 lowest-probability tokens to increase output diversity

<details>
<summary>Answer</summary>
The model restricts sampling to the 10 highest-probability tokens, renormalizes, then samples
</details>

---

## Topic 9: Evaluation

**Question 26**
A model generates "The feline rested on the cushion." The reference is "The cat sat on the mat." BLEU scores this very low. Why?
- The model's response is grammatically incorrect and contains structural errors
- BLEU uses embeddings to measure semantic similarity, penalizing different word choices
- BLEU applies a brevity penalty that strongly punishes responses of similar length
- BLEU counts exact n-gram matches — "feline/rested/cushion" share none with "cat/sat/mat" despite same meaning

<details>
<summary>Answer</summary>
BLEU counts exact n-gram matches — "feline/rested/cushion" share none with "cat/sat/mat" despite same meaning
</details>

---

**Question 27**
What advantage does LLM-as-Judge have over BLEU/ROUGE for assessing instruction-following models?
- It can assess partial credit, nuance, and semantic correctness that n-gram overlap metrics miss
- It is significantly faster and cheaper to compute than lexical overlap metrics
- It requires only the model output and no reference answer to produce a score
- It removes all subjectivity by using a fully deterministic scoring algorithm

<details>
<summary>Answer</summary>
It can assess partial credit, nuance, and semantic correctness that n-gram overlap metrics miss
</details>

---

## Topic 10: RAG

**Question 28**
A chatbot must answer questions about products released last month; the LLM was trained six months ago. Best solution?
- Retrain the LLM from scratch on a corpus that includes the new product information
- Use RAG — retrieve current product documents at query time and inject them into the prompt
- Increase the model's context window to allow it to process longer historical records
- Raise the decoding temperature to encourage the model to generate plausible current details

<details>
<summary>Answer</summary>
Use RAG — retrieve current product documents at query time and inject them into the prompt
</details>

---

**Question 29**
In a RAG pipeline, what is the purpose of the "augment" step?
- Injecting the retrieved documents into the prompt so the LLM generates a grounded response
- Splitting source documents into smaller fixed-size chunks before storing them in the index
- Embedding the user's query into a dense vector for similarity-based retrieval
- Reranking the top retrieved documents by estimated relevance before passing them on

<details>
<summary>Answer</summary>
Injecting the retrieved documents into the prompt so the LLM generates a grounded response
</details>

---

**Question 30**
A legal firm uses RAG over case law. Why is this better than relying on the LLM's parametric memory?
- RAG models have fundamentally larger context windows than standard LLMs
- LLMs are never trained on legal text, so they have no relevant parametric knowledge
- RAG grounds answers in specific retrieved documents that can be cited, reducing hallucination
- RAG inference is significantly faster than standard LLM generation at runtime

<details>
<summary>Answer</summary>
RAG grounds answers in specific retrieved documents that can be cited, reducing hallucination
</details>

---

## Topic 11: Agents vs RAG

**Question 31**
A user asks: "What's today's weather in KC, and should I bring an umbrella?" Which system handles this best?
- A RAG pipeline over a static historical weather knowledge base updated weekly
- A classification model trained to predict weather categories from text descriptions
- A fine-tuned LLM with historical weather patterns baked into its weights
- An agent that calls a live weather API and reasons about the umbrella recommendation

<details>
<summary>Answer</summary>
An agent that calls a live weather API and reasons about the umbrella recommendation
</details>

---

**Question 32**
What distinguishes an agent from a RAG system in terms of decision-making?
- Agents rely exclusively on retrieval; RAG systems can invoke arbitrary external tools
- RAG performs one fixed retrieve-then-generate step; an agent dynamically decides next actions based on results
- Both are equivalent — "agent" is an alternate term for an advanced RAG pipeline
- Agents do not use language models; they rely entirely on rule-based decision trees

<details>
<summary>Answer</summary>
RAG performs one fixed retrieve-then-generate step; an agent dynamically decides next actions based on results
</details>

---

**Question 33**
In the ReAct pattern, what is the role of the "Observation" step?
- The user reviews the model's last output and decides whether to continue
- The LLM generates its final answer based solely on the original query
- The result returned by a tool is fed back to the LLM to inform its next action
- The system retrieves documents from a vector database and scores their relevance

<details>
<summary>Answer</summary>
The result returned by a tool is fed back to the LLM to inform its next action
</details>

---

## Topic 12: Retrieval Methods

**Question 34**
Query: "cardiac arrest warning signs." A document discusses "heart attack symptoms." BM25 scores it very low. Why?
- The document is too long for BM25's term-frequency index to process efficiently
- BM25 uses dense embeddings that map both phrases to dissimilar vector representations
- BM25 applies an inverse document frequency penalty that suppresses common medical terms
- BM25 is keyword-based — "cardiac arrest" and "heart attack" share no overlapping terms

<details>
<summary>Answer</summary>
BM25 is keyword-based — "cardiac arrest" and "heart attack" share no overlapping terms
</details>

---

**Question 35**
When would you prefer hybrid retrieval over pure semantic search?
- When all queries use abstract, conceptual language with no specific technical terminology
- When some queries rely on exact terms like error codes or product IDs that semantic search may miss
- When compute budget is the primary constraint and BM25 alone is too expensive to run
- When the knowledge base is too small to build a meaningful term-frequency index

<details>
<summary>Answer</summary>
When some queries rely on exact terms like error codes or product IDs that semantic search may miss
</details>

---

## Topic 13: Fine-Tuning Types

**Question 36**
During instruction fine-tuning, the loss target is set to -100 for all instruction tokens. What is the effect?
- The loss function skips those positions entirely — only response tokens contribute to the gradient
- The model is penalized more heavily for errors made on instruction-token positions
- The weights in layers that encode instruction tokens are frozen and receive no updates
- The model learns to generate longer and more detailed instructions over repeated training

<details>
<summary>Answer</summary>
The loss function skips those positions entirely — only response tokens contribute to the gradient
</details>

---

**Question 37**
GPT-2 is fine-tuned for binary sentiment classification. What change must be made to the output layer?
- Expand the output layer to the full vocabulary size to enable token-level generation
- Remove the output layer entirely and use the raw final hidden states for classification
- Replace the language modeling head with a linear layer that outputs two class scores
- Freeze the output layer and train only the lower transformer blocks

<details>
<summary>Answer</summary>
Replace the language modeling head with a linear layer that outputs two class scores
</details>

---

**Question 38**
For classification fine-tuning, which token's representation is typically used as input to the classification head?
- The first [BOS] token, which captures a global summary of the full sequence
- The average of all token embeddings pooled across the final hidden layer
- The token with the highest average attention weight across all heads
- The last token in the sequence, which has attended to all preceding context

<details>
<summary>Answer</summary>
The last token in the sequence, which has attended to all preceding context
</details>

---

## Topic 14: LoRA

**Question 39**
A weight matrix has shape 1024×1024. A LoRA adapter with rank 8 is applied. Trainable parameters added?
- 1,048,576 — matching the size of the original weight matrix
- 64 — r × r, the inner product of the two rank dimensions
- 16,384 — two matrices of size 1024×8, one on each side of the bottleneck
- 8,192 — only one adapter matrix of size 1024×8 is trained

<details>
<summary>Answer</summary>
16,384 — two matrices of size 1024×8, one on each side of the bottleneck
</details>

---

**Question 40**
Base model weights are frozen during LoRA. How are adapter outputs combined with the frozen weights?
- The adapter output (B × A × x) is added to the frozen model's output (W × x)
- The adapter output replaces the frozen weight matrix entirely for the adapted layers
- The frozen weights are multiplied element-wise by the adapter output at each layer
- The adapter output is used only at evaluation time and bypassed during training

<details>
<summary>Answer</summary>
The adapter output (B × A × x) is added to the frozen model's output (W × x)
</details>

---

**Question 41**
After LoRA fine-tuning, a developer wants zero inference overhead vs the original model. What should they do?
- Keep adapters separate and apply them as an additive residual during each forward pass
- Merge the adapter weights (B × A) into the original weight matrix W before deployment
- Delete the adapters and retrain the base model using full fine-tuning instead
- Quantize the adapter matrices to 4-bit precision to reduce their runtime footprint

<details>
<summary>Answer</summary>
Merge the adapter weights (B × A) into the original weight matrix W before deployment
</details>

---

## Topic 15: Data & Sampling

**Question 42**
10,000 tokens, context length 512, stride 1. Approximately how many training samples are created?
- 20 samples — 10,000 divided by context length 512
- 512 samples — one per token position within a single context window
- 10,000 samples — one starting position per token regardless of context length
- ~9,488 samples — one sample per valid starting position in the token sequence

<details>
<summary>Answer</summary>
~9,488 samples — one sample per valid starting position in the token sequence
</details>

---

**Question 43**
A researcher uses stride = context_length instead of stride = 1. What is the tradeoff?
- More training samples but with high redundancy and repeated token exposure
- Fewer training samples with no overlapping content — each token appears in exactly one window
- Slower training speed but improved generalization on held-out validation data
- The model loses the ability to learn dependencies that span multiple context windows

<details>
<summary>Answer</summary>
Fewer training samples with no overlapping content — each token appears in exactly one window
</details>

---

## Topic 16: Multi-Head Attention

**Question 44**
A transformer uses 12 attention heads with a model dimension of 768. What dimension does each head operate on?
- 768 — each head uses the full model dimension independently
- 12 — equal to the total number of attention heads
- 64 — the model dimension divided by the number of heads (768 ÷ 12)
- 9,216 — the model dimension multiplied by the number of heads

<details>
<summary>Answer</summary>
64 — the model dimension divided by the number of heads (768 ÷ 12)
</details>

---

**Question 45**
How do different attention heads come to specialize in different linguistic relationships?
- The developer assigns each head an explicit role such as syntax or coreference before training
- Each head uses a slightly different architecture that biases it toward specific pattern types
- Causal masking is applied differently to each head, forcing attention to different positions
- All heads start with random weights and specialize naturally through gradient descent during training

<details>
<summary>Answer</summary>
All heads start with random weights and specialize naturally through gradient descent during training
</details>

---

**Question 46**
After all attention heads compute their outputs, what happens before the result passes to the feed-forward network?
- All head outputs are concatenated and projected back to the model dimension via a learned W_o matrix
- Each head's output is averaged element-wise to produce a single combined representation
- Softmax is applied across all heads to normalize their relative contributions to the output
- The outputs are passed individually through separate feed-forward layers for each head

<details>
<summary>Answer</summary>
All head outputs are concatenated and projected back to the model dimension via a learned W_o matrix
</details>

---

**Question 47**
What can a 12-head model capture that a single-head model fundamentally cannot?
- Longer sequences without needing additional memory or positional encodings
- Multiple distinct relationship types simultaneously — e.g., syntax and coreference in one forward pass
- Exact keyword matches between semantically distant tokens in the sequence
- Lower perplexity on the training set due to having more total attention parameters

<details>
<summary>Answer</summary>
Multiple distinct relationship types simultaneously — e.g., syntax and coreference in one forward pass
</details>
