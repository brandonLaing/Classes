---
type: note
course: CS490
---

# Quiz 1: Introduction, Tokenization & Embeddings

**Question 1**
What is the primary goal of an autoregressive language model such as GPT?
- Translate text into another language
- Classify documents into categories
- **Predict the next token based on previous tokens** ✅ *Correct answer*
- Predict missing words using both left and right context

**Question 2**
Which of the following is an example of Generative AI?
- Decision tree classifier
- Credit card fraud detector
- **Text summarization system** ✅ *Correct answer*
- Spam email classifier

**Question 3**
Why are modern language models called 'large' language models?
- Work with large vocabularies
- **Large amounts of data and compute during training** ✅ *Correct answer*
- Physically large computers
- Process long documents

**Question 4**
How do LLMs typically learn during pretraining?
- Through reinforcement learning only
- **Through self-supervised learning** ✅ *Correct answer*
- Through manually labeled datasets only
- Through expert-written rules

**Question 5**
Why must text be converted into numbers before being processed by an LLM?
- It improves internet speed
- Text files are too large
- Computers cannot store text
- **Neural networks operate on numerical vectors** ✅ *Correct answer*

**Question 6**
What is a token?
- **The basic unit of text** ✅ *Correct answer*
- A GPU used for training models
- A type of neural network layer
- A numerical embedding vector

**Question 7**
What is the purpose of a vocabulary in an LLM?
- To rank generated responses
- **To map tokens to unique integer IDs** ✅ *Correct answer*
- To store model parameters
- To store training documents

**Question 8**
Which special token is commonly used to represent the end of a sequence?
- [BOS]
- [PAD]
- [UNK]
- **[EOS]** ✅ *Correct answer*

**Question 9**
What is one advantage of Byte Pair Encoding (BPE)?
- It eliminates the need for token IDs
- **It can represent unknown words using subwords merges** ✅ *Correct answer*
- It stores words as images
- It requires only labeled data

**Question 10**
What is the main purpose of an embedding?
- To remove punctuation from text
- To compress text files
- To generate labels for training data
- **To convert token IDs into vectors that capture meaning** ✅ *Correct answer*

---

# Quiz 2: Attention Mechanism

**Question 1**
A language model uses the same token embedding for "bank" in "The bank approved the loan" and "The boat reached the river bank." What limitation does this illustrate?
- Token embeddings cannot represent words with more than one meaning at all.
- The tokenizer splits the word differently in the two sentences.
- The embedding vector has too few dimensions to store both senses.
- **A static embedding ignores the surrounding context that shapes a word's meaning.** ✅ *Correct answer*

**Question 2**
At a high level, what does self-attention allow each token in a sequence to do?
- **Gather information from other tokens to refine its own representation.** ✅ *Correct answer*
- Predict the next token directly from its own embedding.
- Compress the whole sequence into a single fixed vector.
- Replace its embedding with that of the most similar token.

**Question 3**
In the search-engine analogy used to explain attention, what does the Key represent?
- The search request a token issues.
- The relevance score computed between two tokens.
- The content a token passes forward once selected.
- **The index entry that other tokens match against.** ✅ *Correct answer*

**Question 4**
How is the attention score between a target token and another token computed?
- **By comparing the target's query with the other token's key.** ✅ *Correct answer*
- By averaging the two tokens' query vectors.
- By comparing the two tokens' value vectors.
- By adding the two tokens' value vectors.

**Question 5**
Softmax is applied to the scaled attention scores. What does this step accomplish?
- It keeps only the single highest score and discards the rest.
- It divides the scores by the key dimension.
- It sets all negative scores to zero.
- **It turns the scores into weights that are non-negative and sum to one.** ✅ *Correct answer*

**Question 6**
Why are the raw attention scores divided by the square root of the key dimension before softmax is applied?
- To force each token to attend to exactly one other token.
- To reduce the number of attention heads required.
- To guarantee that every score is positive.
- **To keep the scores in a range that stabilizes training.** ✅ *Correct answer*

**Question 7**
Once the attention weights are known, how is a token's updated representation produced?
- By selecting the value vector of the highest-weighted token.
- By concatenating every token's query vector.
- By averaging all the key vectors in the sequence.
- **By summing the value vectors weighted by their attention weights.** ✅ *Correct answer*

**Question 8**
Why do GPT-style models apply causal masking during training?
- To let each token use both past and future context.
- To make every token attend equally to all positions.
- **To stop a token from attending to tokens that come after it.** ✅ *Correct answer*
- To reduce the memory used to store attention scores.

**Question 9**
What is the main reason for using multiple attention heads rather than just one?
- To make training faster by doing less computation.
- To remove the need for causal masking.
- **To let the model capture several kinds of relationships in parallel.** ✅ *Correct answer*
- To guarantee that the attention weights sum to one.

**Question 10**
Which components make up a typical Transformer block?
- Tokenizer, embedding layer, and output softmax.
- **Self-attention, a feed-forward network, residual connections, and layer normalization.** ✅ *Correct answer*
- Query, key, and value projection matrices only.
- Causal mask, positional encoding, and a value matrix.

---

# Quiz 3: Finetuning, Pretraining & Evaluation

**Question 1**
Which best characterizes classification finetuning, as opposed to instruction finetuning?
- It trains the model to follow open commands
- It teaches the model to produce longer responses
- It adapts the tokenizer to a new domain
- **It maps inputs to predefined class labels** ✅ *Correct answer*

**Question 2**
One class in a training set vastly outnumbers the other. Which approach directly balances the classes?
- Shuffling the dataset order
- Removing the minority class
- Oversampling the majority class
- **Undersampling the majority class** ✅ *Correct answer*

**Question 3**
To adapt a pretrained generative LLM for classification, how is its output layer changed?
- It is expanded to the full vocabulary size
- **It is resized to the number of target classes** ✅ *Correct answer*
- It is frozen and left unchanged
- It is converted into an embedding layer

**Question 4**
Text inputs in a batch have different lengths. Why are shorter sequences padded?
- To remove rare tokens from the input
- To reduce the number of training epochs
- **To give every sequence the same length** ✅ *Correct answer*
- To expand the model's vocabulary size

**Question 5**
When finetuning, why is training only the last few layers plus the new head often enough?
- Only the last layers have trainable weights
- **Early layers already encode general structure** ✅ *Correct answer*
- Loading the pretrained weights requires it
- Frozen layers hold no useful features

**Question 6**
Which sequence correctly orders the core steps for each training batch?
- Reset gradients, compute loss, update weights, backpropagate
- Update weights, backpropagate, compute loss, reset gradients
- Compute loss, reset gradients, backpropagate, update weights
- **Reset gradients, compute loss, backpropagate, update weights** ✅ *Correct answer*

**Question 7**
How does raising the sampling temperature change generated text?
- It makes output shorter overall
- It disables sampling completely
- It makes output more focused and repetitive
- **It makes output more random and diverse** ✅ *Correct answer*

**Question 8**
Why is evaluating open-ended generation harder than scoring a classifier?
- Classifiers never produce any errors
- Generative models report no metrics
- Generation runs too fast to measure
- **There is rarely one correct answer** ✅ *Correct answer*

**Question 9**
What distinguishes semantic metrics like BERTScore from lexical metrics like BLEU?
- They require exact string matches
- They ignore the reference text entirely
- They only count overlapping n-grams
- **They compare meaning using embeddings** ✅ *Correct answer*

---

# Quiz 4: LoRA

**Question 1**
What problem does LoRA primarily address?
- The slow speed of inference on long inputs
- The limited context window of transformers
- The shortage of labeled data for new tasks
- **The cost of updating every model weight** ✅ *Correct answer*

**Question 2**
How does LoRA represent the update to a pretrained weight matrix?
- As a single dense matrix of equal size
- As a sparse mask over existing weights
- As a scaled copy of the original weights
- **As a product of two smaller matrices** ✅ *Correct answer*

**Question 3**
A weight matrix has shape d × k, and the adapter uses rank r. How many parameters does LoRA add?
- d × k × r
- d × k + r × r
- d × k
- **d × r + r × k** ✅ *Correct answer*

**Question 4**
During LoRA finetuning, which parameters receive gradient updates?
- Both adapters and base weights
- **Only the adapter matrices** ✅ *Correct answer*
- All of the base model weights
- Only the attention projections

**Question 5**
Which parts of a transformer most commonly receive LoRA adapters?
- **The q,k,v projection layers** ✅ *Correct answer*
- The token embedding table
- The layer normalization modules
- The positional encoding vectors

**Question 6**
What do the rank and alpha hyperparameters control?
- The training batch size and epoch count
- The model's sequence length and vocabulary
- **The adapter's capacity and update scale** ✅ *Correct answer*
- The optimizer's learning rate and momentum

**Question 7**
What is the effect of merging LoRA adapter weights into the base model?
- **Inference is simpler with identical behavior** ✅ *Correct answer*
- The adapters continue training automatically
- The base model loses its pretrained knowledge
- The model's parameter count doubles

**Question 8**
Which description matches QLoRA?
- It stabilizes scaling by the rank
- It separates magnitude and direction
- **It quantizes the frozen base model** ✅ *Correct answer*
- It varies the rank across layers
