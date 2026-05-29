# GEN AI & LLM Interview Notes (Revision + Interview Ready)

---

# 1. What is Generative AI?

## Definition

Generative AI is a type of Artificial Intelligence that can create new content such as text, images, audio, videos, and code based on patterns learned from existing data.

### Examples

* ChatGPT → Generates text
* GitHub Copilot → Generates code
* Midjourney → Generates images
* Sora → Generates videos

### Interview Answer

**Q: What is Generative AI?**

**A:**
Generative AI is a branch of AI that creates new content by learning patterns from large amounts of training data. Unlike traditional AI, which mainly classifies or predicts, Generative AI can generate text, images, code, audio, and videos. Examples include ChatGPT, Copilot, and Midjourney.

---

# 2. What is an LLM?

## Definition

LLM stands for **Large Language Model**.

It is a deep learning model trained on massive amounts of text data to understand and generate human-like language.

### Examples

* ChatGPT
* Gemini
* Claude
* Llama

---

## USP of LLM

USP = Unique Selling Proposition

### Main USP

LLMs can understand context and generate human-like responses.

### Key Advantages

* Understand natural language
* Generate text like humans
* Answer questions
* Write code
* Summarize documents
* Translate languages
* Maintain conversation context

### Interview Answer

**Q: What is the USP of LLMs?**

**A:**
The biggest USP of LLMs is their ability to understand context and generate human-like text. They can perform multiple language tasks such as question answering, summarization, translation, content generation, and coding using a single model.

---

# 3. What is GPT?

GPT stands for:

| G          | P           | T           |
| ---------- | ----------- | ----------- |
| Generative | Pre-trained | Transformer |

### Generative

Can generate new text.

### Pre-trained

Already trained on huge datasets before being used.

### Transformer

Uses Transformer architecture to understand relationships between words.

### Interview Answer

**Q: What does GPT stand for?**

**A:**
GPT stands for Generative Pre-trained Transformer. It is a language model that generates text, is pre-trained on large datasets, and uses Transformer architecture for understanding language and context.

---

# 4. How LLMs Work (Big Picture)

Think of LLMs as extremely advanced next-word prediction machines.

### Core Idea

Input Tokens → Transformer → Predict Next Token → Output

Example:

Input:

```
I love playing
```

Prediction:

```
cricket
```

Then:

```
I love playing cricket
```

The model keeps predicting one token at a time until the response is complete.

---

## GPT Architecture

```
Input Text
    ↓
Tokenization
    ↓
Embeddings
    ↓
Positional Encoding
    ↓
Transformer Layers
    ↓
Next Token Prediction
    ↓
Generated Output
```

---

## Interview Answer

**Q: How does an LLM work internally?**

**A:**
An LLM first converts text into tokens. These tokens are transformed into numerical vectors called embeddings. Positional encoding is added so the model understands word order. The Transformer architecture processes the tokens using attention mechanisms to understand relationships and context. Finally, the model predicts the most probable next token repeatedly until a complete response is generated.

---

# 5. Transformer Architecture

Transformer is the heart of modern LLMs.

### Before Transformers

Models used:

* RNN
* LSTM

Problems:

* Slow training
* Difficulty remembering long context

### Transformer Advantages

* Parallel processing
* Faster training
* Better long-range understanding
* Scalable

---

## Interview Answer

**Q: Why are Transformers used in LLMs?**

**A:**
Transformers are used because they process text in parallel, capture long-range dependencies, train faster, and understand context more effectively than RNNs and LSTMs.

---

# 6. Tokenization

## Definition

Tokenization is the process of converting text into smaller units called tokens.

### Example

Input:

```
I love AI
```

Tokens:

```
["I", "love", "AI"]
```

---

## Why Tokenization?

Computers do not understand text.

Computers understand numbers.

So:

```
"I" → 101
"love" → 342
"AI" → 765
```

This conversion process is called tokenization.

---

## Detokenization

Converting numbers back into human-readable text.

```
Numbers → Words
```

---

## Tiktoken

Useful tokenizer used by OpenAI.

You can explore tokenization using:

Tiktokenizer website.

---

## Interview Answer

**Q: What is Tokenization?**

**A:**
Tokenization is the process of converting text into smaller units called tokens and then mapping those tokens into numerical values that a machine learning model can process.

---

# 7. Embeddings

## Definition

Vector Embedding is a numerical representation of text that captures its meaning.

---

## Simple Understanding

Words with similar meanings have similar vectors.

Example:

```
King
Queen
Prince
Princess
```

Their vectors will be close together.

---

## Semantic Meaning

Semantic meaning means understanding the actual meaning and context of words rather than just matching exact words.

---

## Interview Answer

**Q: What are Embeddings?**

**A:**
Embeddings are dense numerical vectors that represent the semantic meaning of words, sentences, or documents. Similar concepts have vectors located close together in vector space.

---

# 8. Positional Encoding

## Problem

Transformer sees all tokens together.

How does it know which word came first?

Example:

```
Dog ate cat
```

and

```
Cat ate dog
```

Same words.

Different meanings.

---

## Solution

Positional Encoding

Each token receives position information.

Example:

```
Dog → Position 0
Ate → Position 1
Cat → Position 2
```

---

## Definition

Positional Encoding is a technique used to provide information about the order of tokens in a sequence.

---

## Interview Answer

**Q: Why is Positional Encoding needed?**

**A:**
Transformers process tokens in parallel and do not naturally understand sequence order. Positional Encoding provides information about token positions so the model can understand sentence structure and meaning.

---

# 9. Self-Attention

## Definition

Self-Attention allows a word to look at other words in the sentence and determine which ones are important.

---

## Example

```
River Bank
```

vs

```
ICICI Bank
```

Same word:

```
Bank
```

Different meanings.

The surrounding words determine the meaning.

---

## Self-Attention helps the model:

* Understand context
* Resolve ambiguity
* Focus on relevant words

---

## Interview Answer

**Q: What is Self-Attention?**

**A:**
Self-Attention is a mechanism that enables a model to determine the importance of different words in a sentence relative to one another. It helps the model understand context and relationships between words.

---

# 10. Multi-Head Attention

## Definition

Instead of looking at the sentence from one perspective, the model looks from multiple perspectives simultaneously.

---

### Example

One attention head focuses on:

* Subject

Another focuses on:

* Verb

Another focuses on:

* Object

---

### Benefit

More comprehensive understanding of language.

---

## Interview Answer

**Q: What is Multi-Head Attention?**

**A:**
Multi-Head Attention uses multiple attention mechanisms in parallel. Each attention head learns different relationships within the input, enabling the model to capture richer contextual information.

---

# 11. Layer Normalization

## Purpose

Keeps values stable during training.

Benefits:

* Faster training
* Stable learning
* Prevents exploding values

---

## Interview Answer

**Q: Why is Layer Normalization used?**

**A:**
Layer Normalization stabilizes the learning process by normalizing activations across layers, resulting in faster convergence and improved training stability.

---

# 12. Feed Forward Network (FFN)

## Purpose

After attention understands relationships, FFN performs deeper processing on each token.

Think:

```
Attention = Understanding

FFN = Thinking
```

---

## Interview Answer

**Q: What is the role of FFN in Transformers?**

**A:**
The Feed Forward Network processes token representations after attention mechanisms. It helps extract higher-level features and improve understanding.

---

# 13. Complete LLM Pipeline

### Step 1

Tokenization

```
Text → Tokens
```

### Step 2

Embeddings

```
Tokens → Vectors
```

### Step 3

Positional Encoding

```
Add position information
```

### Step 4

Multi-Head Attention

```
Understand context
```

### Step 5

Layer Normalization

```
Stabilize learning
```

### Step 6

Feed Forward Network

```
Deeper processing
```

### Step 7

Layer Normalization

```
Further stabilization
```

### Step 8

Output Layer

```
Predict next token
```

### Step 9

Repeat

```
Generate complete response
```

---

# Agentic AI vs Generative AI

| Feature    | Generative AI     | Agentic AI                       |
| ---------- | ----------------- | -------------------------------- |
| Purpose    | Generate content  | Perform tasks                    |
| Output     | Text, image, code | Actions + decisions              |
| Autonomy   | Low               | High                             |
| Planning   | No                | Yes                              |
| Tool Usage | Optional          | Core feature                     |
| Memory     | Limited           | Usually uses memory              |
| Example    | ChatGPT response  | AI booking flights automatically |

---

## Generative AI

Generates content only.

Example:

```
Write an email.
Generate code.
Summarize a document.
```

---

## Agentic AI

Can:

* Plan
* Decide
* Take actions
* Use tools
* Work toward goals

Example:

```
Read emails
Schedule meetings
Book flights
Generate reports
Send notifications
```

without human intervention at every step.

---

# Types of AI (Interview)

## 1. Traditional AI

Rule-based systems.

Example:

```
If A happens → Do B
```

---

## 2. Machine Learning

Learns patterns from data.

Example:

Spam Detection

---

## 3. Deep Learning

Uses neural networks.

Example:

Image Recognition

---

## 4. Generative AI

Creates new content.

Example:

ChatGPT

---

## 5. Agentic AI

Autonomous task execution.

Example:

AI Research Agent

---

# 2-Minute Interview Summary

If an interviewer asks:

**"Explain how GPT or LLM works."**

Answer:

> LLMs are large language models trained on massive text datasets. They work by predicting the next token in a sequence. First, text is converted into tokens through tokenization. These tokens are transformed into embeddings that capture semantic meaning. Positional encoding is added so the model understands word order. The Transformer architecture then processes the tokens using self-attention and multi-head attention to understand context and relationships between words. Feed Forward Networks further process the information, and the model predicts the next token repeatedly until a complete response is generated. GPT stands for Generative Pre-trained Transformer and is one of the most popular examples of an LLM.

This answer alone can handle 70–80% of fresher-level GenAI interview questions.
