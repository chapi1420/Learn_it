# 07 · LLMs and RAG

**Goal:** build useful apps on top of large language models, using your own data.

## Why this comes here
With deep learning behind you, an LLM is a familiar idea: a big transformer that predicts the next token. This stage is about **using** them well. RAG (retrieval-augmented generation) gives a model the right information at the right time, and it's the most common pattern in real AI products.

## What to learn
- [ ] **Calling an LLM API:** messages, system prompts, temperature, streaming
- [ ] **Prompting** and **structured output** (JSON)
- [ ] **Embeddings and vector search**
- [ ] **RAG:** chunking, retrieval, hybrid search, re-ranking
- [ ] **Evaluation:** how to measure whether answers are correct and grounded

## Projects I built at this stage
- [RAG_on_nutrition](https://github.com/chapi1420/RAG_on_nutrition): RAG from scratch over a textbook (in progress)
- [RAG_course](https://github.com/chapi1420/RAG_course): LangChain, Chroma and IBM watsonx

## Free resources
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course)
- The API docs of whichever model provider you use

## You're ready to move on when you can
- Build a chatbot that answers questions about your own documents and cites where each answer came from
- Measure its quality with a test set, not by feel

*Notes for this stage arrive on Days 46–60 of the [100-day challenge](../100-DAYS.md).*
