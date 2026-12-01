# 08 · AI Agents

**Goal:** build AI systems that take actions (call tools, use data, finish multi-step tasks), safely.

## Why this comes here
An agent is an LLM in a loop: think, use a tool, look at the result, repeat. You need stage 07 (and RAG, which often becomes one of the agent's tools) before this makes sense.

## What to learn
- [ ] **The agent loop** and **tool calling**
- [ ] **Memory:** short-term and long-term
- [ ] **Planning** for multi-step tasks
- [ ] **MCP (Model Context Protocol):** a standard way to connect tools to models
- [ ] **Guardrails:** limits, confirmations, safe defaults
- [ ] **Evaluating agents**, and when *not* to use one

## Free resources
- [Hugging Face Agents Course](https://huggingface.co/learn/agents-course)
- [Model Context Protocol docs](https://modelcontextprotocol.io/)

## You're ready to move on when you can
- Build an agent from scratch (no framework) that uses at least two tools
- Explain how you'd stop it from doing something harmful or expensive

*Notes for this stage arrive on Days 61–75 of the [100-day challenge](../100-DAYS.md).*
