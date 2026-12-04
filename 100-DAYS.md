# 100 Days of learn_it

My build-in-public schedule for filling in the [roadmap](README.md#the-roadmap), one small step a day.
Each day produces something real: a note, a notebook, an exercise, or a project step.

## How each day works (15–60 minutes)

1. Open an issue with the day's goal, e.g. `Day 9: Broadcasting explained`.
2. Create a branch, do the work, open a PR that says `Closes #<issue>`.
3. Merge it and add one line to `LOG.md`: what you did and one thing you learned.

**Rules**
- Small but real. A short explanation with one working example is a finished day.
- If you miss a day, don't jump ahead. Pick up where you stopped.
- Every 7th day is a **review day**: write a short weekly retro in `LOG.md` and fix one old thing.
- Share your progress publicly on Days 30, 60 and 100. That is how people find the repo.

## Badges you earn along the way

| Badge | When it happens in this plan |
|---|---|
| YOLO | Day 1: merge your own PR without a review |
| Pull Shark | Day 2: 2 merged PRs. Next tier at 16 PRs (around Day 16) |
| Quickdraw | Day 3: open and close an issue within 5 minutes |
| Pair Extraordinaire | Any merged PR with a co-authored commit (pairing with a friend or with Claude). Next tiers at 10, 24, 48 |
| Galaxy Brain | Answers you give in Discussions that get marked as accepted (2, then 8, 16, 32) |
| Starstruck | 16 stars on the repo. Comes from good content and the Day 30/60/100 posts |

Keep the repo **public** so the work counts on your profile.

---

## Phase 0: Setup (Days 1–5)

- [x] **Day 1**: Connect the local folder to GitHub, add `.gitignore`, `LOG.md` and this plan. First PR: README skeleton. Merge it yourself.
- [x] **Day 2**: Beginner roadmap diagram in the README, numbered stage folders with a README each, and a cleanup of the older notes.
- [x] **Day 3**: Issue template and PR template in `.github/`. Open and close a small issue (like a typo) within 5 minutes.
- [ ] **Day 4**: Foundations notes: the terminal and Git commands I use every day → `01-foundations/git-and-terminal.md`
- [ ] **Day 5**: Turn on GitHub Discussions and post "Ask me anything about learning AI". Add a GitHub Action that checks links in markdown files.

## Phase 1: ML foundations (Days 6–30)

- [ ] **Day 6**: NumPy arrays: creating them, shape, dtype → `05-machine-learning/numpy/01-arrays.ipynb`
- [ ] **Day 7**: Review: Week 1 retro
- [ ] **Day 8**: Indexing, slicing, boolean masks → `05-machine-learning/numpy/02-indexing.ipynb`
- [ ] **Day 9**: Broadcasting, with diagrams → `05-machine-learning/numpy/03-broadcasting.ipynb`
- [ ] **Day 10**: Vectorization: loops vs. vectorized code, with timings → `05-machine-learning/numpy/04-vectorization.ipynb`
- [ ] **Day 11**: Linear algebra in NumPy: dot, matmul, norms → `05-machine-learning/numpy/05-linalg.ipynb`
- [ ] **Day 12**: Mini project: linear regression from scratch in NumPy → `05-machine-learning/projects/linreg-numpy/`
- [ ] **Day 13**: pandas basics: Series, DataFrame, reading CSV → `05-machine-learning/pandas/01-basics.ipynb`
- [ ] **Day 14**: Review: Week 2 retro
- [ ] **Day 15**: pandas cleaning: missing values, types, duplicates
- [ ] **Day 16**: pandas: groupby, merge, pivot
- [ ] **Day 17**: Visualization essentials with matplotlib and seaborn → `05-machine-learning/viz/`
- [ ] **Day 18**: Mini project: explore a public dataset (EDA) → `05-machine-learning/projects/eda/`
- [ ] **Day 19**: Math note: derivatives and gradient descent, explained simply → `04-math/gradient-descent.md`
- [ ] **Day 20**: Probability and statistics cheat sheet → `04-math/stats.md`
- [ ] **Day 21**: Review: Week 3 retro
- [ ] **Day 22**: scikit-learn workflow: train/test split, fit, predict → `05-machine-learning/sklearn/01-workflow.ipynb`
- [ ] **Day 23**: Classification: logistic regression, plus accuracy, precision, recall and F1
- [ ] **Day 24**: Decision trees and random forests
- [ ] **Day 25**: Overfitting, cross-validation, regularization
- [ ] **Day 26**: Feature engineering and pipelines
- [ ] **Day 27**: Unsupervised learning: k-means and PCA
- [ ] **Day 28**: Review: Week 4 retro
- [ ] **Day 29**: Project: end-to-end ML project (data → model → evaluation → README)
- [ ] **Day 30**: Write-up: "What I'd tell my past self about ML basics" in `05-machine-learning/README.md`. **Share post #1.**

## Phase 2: Deep learning (Days 31–45)

- [ ] **Day 31**: PyTorch tensors and autograd → `06-deep-learning/01-tensors.ipynb`
- [ ] **Day 32**: A tiny neural network from scratch in NumPy (forward and backward pass)
- [ ] **Day 33**: PyTorch training loop: an MLP on MNIST
- [ ] **Day 34**: Loss functions and optimizers explained
- [ ] **Day 35**: Review: Week 5 retro
- [ ] **Day 36**: CNNs: convolution and pooling; a small CIFAR-10 model
- [ ] **Day 37**: Transfer learning with a pretrained model
- [ ] **Day 38**: Sequences: how RNNs work, and why attention came next
- [ ] **Day 39**: Attention and transformers, with a diagram → `06-deep-learning/transformers.md`
- [ ] **Day 40**: Tokenization: BPE, tokens, context windows
- [ ] **Day 41**: Embeddings: what they are, with a cosine-similarity demo
- [ ] **Day 42**: Review: Week 6 retro
- [ ] **Day 43**: Using a pretrained transformer (Hugging Face) for text classification
- [ ] **Day 44**: Fine-tuning a small model (and what LoRA is)
- [ ] **Day 45**: Project + write-up: an image or text classifier with a small demo

## Phase 3: LLMs and RAG (Days 46–60)

- [ ] **Day 46**: Calling an LLM API: messages, system prompts, temperature → `07-llms-and-rag/01-llm-api.ipynb`
- [ ] **Day 47**: Prompting patterns that actually work, with examples
- [ ] **Day 48**: Structured output (JSON) and streaming
- [ ] **Day 49**: Review: Week 7 retro
- [ ] **Day 50**: RAG explained, with a diagram → `07-llms-and-rag/rag.md`
- [ ] **Day 51**: Loading documents and chunking strategies
- [ ] **Day 52**: Embeddings and a vector store (FAISS or Chroma)
- [ ] **Day 53**: Retrieval: top-k and hybrid search (keyword + vector)
- [ ] **Day 54**: Re-ranking results
- [ ] **Day 55**: Build: a RAG app that answers questions about this repo's notes → `07-llms-and-rag/projects/ask-learn-it/`
- [ ] **Day 56**: Review: Week 8 retro
- [ ] **Day 57**: Evaluating RAG: a test question set, retrieval hit rate, faithfulness
- [ ] **Day 58**: Common RAG failures and how to fix them
- [ ] **Day 59**: Improve the RAG project using your evaluation results
- [ ] **Day 60**: Write-up: what you learned about RAG. **Share post #2.**

## Phase 4: Agents (Days 61–75)

- [ ] **Day 61**: What an agent is: the think → act → observe loop, with a diagram → `08-agents/agent-loop.md`
- [ ] **Day 62**: Tool calling from scratch
- [ ] **Day 63**: Review: Week 9 retro
- [ ] **Day 64**: An agent with two tools (calculator and web search)
- [ ] **Day 65**: Memory: short-term vs. long-term
- [ ] **Day 66**: Planning and multi-step tasks
- [ ] **Day 67**: MCP: what it is; build a tiny MCP server
- [ ] **Day 68**: An agent that uses your RAG app as a tool
- [ ] **Day 69**: Guardrails: step limits, cost limits, asking for confirmation before risky actions
- [ ] **Day 70**: Review: Week 10 retro
- [ ] **Day 71**: Multi-agent patterns: when they help and when they don't
- [ ] **Day 72**: Evaluating agents
- [ ] **Day 73**: Project: a "learning buddy" agent that quizzes you from the repo's notes
- [ ] **Day 74**: Polish the project: README and a demo GIF
- [ ] **Day 75**: Write-up: what you learned about agents

## Phase 5: Web (Days 76–88)

- [ ] **Day 76**: FastAPI basics → `03-web/fastapi/01-basics/`
- [ ] **Day 77**: Review: Week 11 retro
- [ ] **Day 78**: An API for your RAG/agent project
- [ ] **Day 79**: Authentication basics (API keys, JWT)
- [ ] **Day 80**: Database with SQLite or Postgres
- [ ] **Day 81**: Frontend basics with React or Next.js
- [ ] **Day 82**: A chat UI that calls your API, with streaming
- [ ] **Day 83**: Docker: put the backend in a container
- [ ] **Day 84**: Review: Week 12 retro
- [ ] **Day 85**: Deploy it (Render, Fly.io or Vercel)
- [ ] **Day 86**: Tests and GitHub Actions CI for the web app
- [ ] **Day 87**: Logging, monitoring and keeping API costs under control
- [ ] **Day 88**: Write-up: what you learned about building for the web

## Phase 6: Mobile (Days 89–96)

- [ ] **Day 89**: Native Kotlin vs. Flutter vs. React Native: pick one and explain why → `09-mobile/choosing-a-framework.md`
- [ ] **Day 90**: Hello-world app with navigation
- [ ] **Day 91**: Review: Week 13 retro
- [ ] **Day 92**: A chat screen that calls your deployed API
- [ ] **Day 93**: Local storage and offline handling
- [ ] **Day 94**: Polish the UI and add an app icon
- [ ] **Day 95**: Build a release (APK) and take screenshots
- [ ] **Day 96**: Write-up: what you learned about mobile

## Phase 7: Finish (Days 97–100)

- [ ] **Day 97**: Final README polish: table of contents, screenshots, status badges
- [ ] **Day 98**: Review: the full 100-day retro
- [ ] **Day 99**: Release `v1.0` on GitHub Releases with a changelog
- [ ] **Day 100**: Write a post about your 100 days and pin the repo on your profile. **Share post #3.**
