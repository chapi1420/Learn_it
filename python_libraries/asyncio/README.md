# Python AsyncIO

## Table of Contents
1. [Introduction](#introduction)
2. [Basics of AsyncIO](#basics-of-asyncio)
   1. [Coroutines](#coroutines)
   2. [Event Loop](#event-loop)
   3. [Tasks and Futures](#tasks-and-futures)
3. [When to Use It](#when-to-use-it)
   1. [Network Programming](#network-programming)
   2. [I/O-bound Work](#io-bound-work)
   3. [Concurrency Is Not Parallelism](#concurrency-is-not-parallelism)
4. [Advantages and Limitations](#advantages-and-limitations)
5. [Getting Started](#getting-started)
   1. [A First Example](#a-first-example)
   2. [A Real-World Example](#a-real-world-example)
6. [Common Mistakes](#common-mistakes)
7. [Resources](#resources)

## Introduction
AsyncIO is part of Python's standard library. It lets you write **concurrent** code with the `async`/`await` syntax. It's built for I/O-bound work such as network requests and file or database access. While one task waits for I/O, the program runs other tasks instead of sitting idle.

## Basics of AsyncIO

### Coroutines
A coroutine is a function defined with `async def`. Calling it doesn't run it. It returns a coroutine object, which runs when you `await` it or hand it to the event loop. `await` marks the points where a coroutine pauses and lets other work run.

### Event Loop
The event loop is the core of AsyncIO. It runs one coroutine at a time, and when that coroutine hits an `await` on something that isn't ready yet (like a network response), it switches to another coroutine that can make progress. `asyncio.run()` creates the loop, runs your main coroutine and closes the loop.

### Tasks and Futures
- A **Future** is a placeholder for a result that isn't ready yet.
- A **Task** wraps a coroutine and schedules it to run on the event loop. Create one with `asyncio.create_task()`. A Task is a kind of Future.
- To run many coroutines at once and wait for all of them, use `asyncio.gather()` or, from Python 3.11, `asyncio.TaskGroup`.

## When to Use It

### Network Programming
Web servers, API clients, chat apps and scrapers spend most of their time waiting on the network. AsyncIO can handle thousands of connections in a single thread.

### I/O-bound Work
Use it whenever a program mostly **waits**: web requests, database queries, calls to an LLM API. While one request waits, the others can run.

### Concurrency Is Not Parallelism
AsyncIO runs on **one thread on one CPU core**. It's concurrent (tasks take turns while they wait), not parallel (tasks running at the same instant).
- Waiting on I/O → `asyncio`
- Heavy CPU work (math, image processing) → `multiprocessing` or `concurrent.futures.ProcessPoolExecutor`
- A blocking library you can't change → `asyncio.to_thread()`

## Advantages and Limitations

**Advantages**
- Handles many I/O operations at once with very little overhead
- `async`/`await` reads almost like normal sequential code, without the "callback hell" of older callback-based styles
- Built in. Nothing to install.

**Limitations**
- Doesn't make CPU-heavy code faster
- One blocking call (like `time.sleep()` or `requests.get()`) freezes every task
- "Async spreads": a function that awaits must itself be `async`, so mixing async and normal code takes care
- Many popular libraries are synchronous, so you often need async alternatives (`aiohttp`, `httpx`, `asyncpg`)

## Getting Started

### A First Example
Three tasks that each "wait" for one second finish in about **one** second in total, not three:

```python
import asyncio
import time


async def make_tea(name: str, seconds: float) -> str:
    print(f"start {name}")
    await asyncio.sleep(seconds)  # waiting, so other tasks can run
    print(f"done  {name}")
    return name


async def main():
    start = time.perf_counter()
    results = await asyncio.gather(
        make_tea("green tea", 1),
        make_tea("black tea", 1),
        make_tea("mint tea", 1),
    )
    print(results, f"in {time.perf_counter() - start:.1f}s")


asyncio.run(main())
```

### A Real-World Example
Fetching several web pages at the same time. This needs the `aiohttp` library: `pip install aiohttp`.

```python
import asyncio

import aiohttp


async def fetch_url(session, url):
    async with session.get(url) as response:
        return url, response.status


async def main():
    urls = [
        "https://www.python.org",
        "https://docs.python.org",
        "https://pypi.org",
    ]
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(*(fetch_url(session, url) for url in urls))

    for url, status in results:
        print(status, url)


asyncio.run(main())
```

## Common Mistakes
- **Forgetting `await`.** `make_tea("x", 1)` without `await` does nothing and Python warns "coroutine was never awaited".
- **Using `time.sleep()` inside async code.** It blocks the whole event loop. Use `await asyncio.sleep()`.
- **Awaiting in a loop when you meant to run things together.** `for u in urls: await fetch(u)` runs one after another. Use `gather()` to run them concurrently.

## Resources
- [asyncio documentation](https://docs.python.org/3/library/asyncio.html)
- [Coroutines and Tasks](https://docs.python.org/3/library/asyncio-task.html)
- [Real Python: Async IO in Python](https://realpython.com/async-io-python/)
