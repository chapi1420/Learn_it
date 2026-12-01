# Learn It

A beginner-friendly roadmap from your first line of code to shipping AI apps on the web and on mobile.

This is the path I'd recommend to anyone starting out: what to learn, in what order, and why. Each stage has its own folder with notes, code, free resources and a clear "you're ready to move on when…" checkpoint.

> **Building in public:** I'm adding one small piece to this repo every day for 100 days.
> Follow along in [100-DAYS.md](100-DAYS.md) and the daily [LOG.md](LOG.md).

## The roadmap

```mermaid
flowchart TD
    F["01 · Foundations<br/>Terminal, Git, Python"] --> A["02 · Algorithms<br/>Big-O, data structures"]

    A --> W["03 · Web<br/>HTTP, APIs, databases"]
    W --> MO["09 · Mobile<br/>Apps that call your API"]

    A --> M["04 · Math<br/>Linear algebra, calculus, stats"]
    M --> ML["05 · Machine Learning<br/>NumPy, pandas, scikit-learn"]
    ML --> DL["06 · Deep Learning<br/>PyTorch, transformers"]
    DL --> LLM["07 · LLMs and RAG<br/>Prompting, embeddings, retrieval"]
    LLM --> AG["08 · Agents<br/>Tools, memory, MCP"]

    W --> CAP(["Capstone<br/>Ship a full AI app"])
    AG --> CAP
    MO --> CAP
```

After the foundations, the path splits into two tracks that meet at the end:

- **Builder track** (03 → 09): make things people can open and use.
- **AI track** (04 → 08): make things that are smart.

**New to programming?** Go in number order. Web (03) comes before the AI track on purpose: you get visible results quickly, and later you'll need an API to put your models behind.
**Already know how to code?** Start at the first stage you can't pass the "ready to move on" checkpoint for.

## Stages

| # | Stage | You'll learn | Status |
|---|---|---|---|
| 01 | [Foundations](01-foundations/) | Terminal, Git, Python, async programming | Notes started |
| 02 | [Algorithms](02-algorithms/) | Big-O, sorting, trees, problem solving | Notes started |
| 03 | [Web](03-web/) | HTTP, APIs, SQL, frontend, deployment | Days 76–88 |
| 04 | [Math](04-math/) | Linear algebra, calculus, probability | Days 19–20 |
| 05 | [Machine Learning](05-machine-learning/) | NumPy, pandas, scikit-learn, evaluation | Days 6–30 |
| 06 | [Deep Learning](06-deep-learning/) | Neural networks, PyTorch, transformers | Days 31–45 |
| 07 | [LLMs and RAG](07-llms-and-rag/) | LLM APIs, embeddings, retrieval | Days 46–60 |
| 08 | [Agents](08-agents/) | Tool use, memory, MCP, guardrails | Days 61–75 |
| 09 | [Mobile](09-mobile/) | Apps that talk to your API | Days 89–96 |
| — | [Extras](extras/) | Side quests, like Lisp | Whenever |

The 100-day challenge doesn't go in roadmap order. It starts with the AI track, the deepest part, while the roadmap above stays the recommended order for learners.

## How to use this repo

- **Following the roadmap:** open a stage folder, work through its checklist and use the free resources it links.
- **Need one topic:** jump straight to its folder from the table above.
- **Have a question:** open an issue and I'll answer it.

## License

[MIT](LICENSE)
