# Async Lab 🧪

A collection of Python asyncio patterns, anti-patterns, and performance benchmarks. This project demonstrates common async/await pitfalls and their solutions through practical examples.

## 📋 Overview

This lab contains various test cases exploring:
- **Performance benchmarks** across different async frameworks
- **Common async anti-patterns** and how to avoid them
- **Best practices** for handling CPU-bound work in async code
- **Concurrency control** patterns

## 🚀 Quick Start

### Prerequisites
- Docker
- Bash/Zsh

### Running the Lab

```bash
sh ./run.sh
```

This script will:
1. Build a Docker container with Python 3.12
2. Run the lab with constrained resources (1GB RAM, 1 CPU core)

### Selecting Test Cases

Edit [lab/main.py](lab/main.py) to uncomment the desired test case:

```python
import asyncio

# Benchmark cases
# from cases.bench_asyncio import main
# from cases.bench_uvloop import main
# from cases.bench_trio import main

# Anti-pattern examples
# from cases.blocking_sleep import main
# from cases.task_explosion import main
# from cases.no_backpressure import main

# Solution examples
# from cases.semaphore_fix import main
# from cases.queue_backpressure import main
# from cases.cpu_hashlib_executor import main
from cases.cpu_hashlib import main  # Currently selected

if __name__ == "__main__":
    asyncio.run(main())
```

## 📚 Test Cases

### Performance Benchmarks

#### `bench_asyncio.py`
Standard asyncio event loop benchmark creating 50,000 tasks.

#### `bench_uvloop.py`
Performance comparison using uvloop (faster event loop implementation).

#### `bench_trio.py`
Trio framework benchmark demonstrating structured concurrency.

### Anti-Patterns ❌

#### `blocking_sleep.py`
**Problem:** Using `time.sleep()` instead of `await asyncio.sleep()`
- Blocks the entire event loop
- Prevents other tasks from running

#### `task_explosion.py`
**Problem:** Creating 200,000 concurrent tasks without limits
- Memory exhaustion
- System overload

#### `no_backpressure.py`
**Problem:** Producer-consumer without backpressure control
- Unbounded memory growth
- No coordination between producer and consumer

#### `cpu_hashlib_async_bad.py` / `cpu_json_bad.py`
**Problem:** Running CPU-intensive work directly in async functions
- Blocks the event loop
- Defeats the purpose of async

### Solutions ✅

#### `semaphore_fix.py`
**Solution:** Using `asyncio.Semaphore` to limit concurrency
```python
sem = asyncio.Semaphore(1000)  # Max 1000 concurrent tasks
```

#### `queue_backpressure.py`
**Solution:** Using `asyncio.Queue` with maxsize for backpressure
```python
queue = asyncio.Queue(maxsize=1000)
```

#### `cpu_hashlib_executor.py`
**Solution:** Offloading CPU work to thread pool
```python
with ThreadPoolExecutor(max_workers=2) as pool:
    await loop.run_in_executor(pool, cpu_work)
```

#### `cpu_hashlib_to_thread.py`
**Solution:** Using `asyncio.to_thread()` (Python 3.9+)
```python
await asyncio.to_thread(cpu_work)
```

## 🛠️ Project Structure

```
async-lab/
├── docker/
│   └── Dockerfile          # Python 3.12 container setup
├── lab/
│   ├── main.py            # Entry point
│   ├── bench/
│   │   └── runner.py      # Benchmark utilities
│   ├── cases/             # Test case implementations
│   │   ├── bench_*.py     # Performance benchmarks
│   │   ├── *_bad.py       # Anti-patterns
│   │   └── *_fix.py       # Solutions
│   ├── core/              # Core utilities
│   ├── metrics/           # Performance metrics
│   └── utils/             # Helper functions
└── run.sh                 # Build and run script
```

## 🎓 Key Learnings

### 1. Never Block the Event Loop
```python
# ❌ Bad
time.sleep(5)

# ✅ Good
await asyncio.sleep(5)
```

### 2. Limit Concurrent Tasks
```python
# ❌ Bad - Creates too many tasks
tasks = [asyncio.create_task(work(i)) for i in range(200_000)]

# ✅ Good - Use semaphore
sem = asyncio.Semaphore(1000)
async def limited_work(i):
    async with sem:
        return await work(i)
```

### 3. Handle CPU-Bound Work Properly
```python
# ❌ Bad - Blocks event loop
async def process():
    heavy_computation()  # CPU-intensive

# ✅ Good - Use executor
async def process():
    await asyncio.to_thread(heavy_computation)
```

### 4. Implement Backpressure
```python
# ❌ Bad - Unbounded growth
async def producer(items):
    for i in range(1000000):
        items.append(i)  # No limit

# ✅ Good - Queue with maxsize
queue = asyncio.Queue(maxsize=1000)
await queue.put(item)  # Blocks when full
```

## 🔧 Dependencies

- Python 3.12
- uvloop (high-performance event loop)
- trio (structured concurrency framework)

## 📝 Notes

- Each test case is designed to run independently
- Resource constraints in Docker help demonstrate memory/CPU issues
- Some anti-pattern examples may intentionally fail or hang

## 🤝 Contributing

Feel free to add new test cases demonstrating:
- Additional async patterns
- Performance optimizations
- Real-world scenarios
- Framework comparisons

## 📖 Further Reading

- [PEP 492 - Coroutines with async/await](https://www.python.org/dev/peps/pep-0492/)
- [asyncio Documentation](https://docs.python.org/3/library/asyncio.html)
- [Trio Documentation](https://trio.readthedocs.io/)
- [uvloop Project](https://github.com/MagicStack/uvloop)

## ⚠️ Important Notes

### Framework Compatibility

Different async frameworks cannot be mixed:

- **asyncio** → Use `asyncio.run(main())`
- **trio** → Use `trio.run(main)`
- **uvloop** → Set as asyncio event loop policy

Make sure your `main.py` uses the correct runner for the imported test case.


## Contributing
Contributions are welcome! Please open issues or pull requests for new test cases, improvements, or bug fixes.

## Contact
For questions or suggestions, please open an issue on the GitHub repository.

[GitHub](https://github.com/firdavsdev)
[Telegram](https://t.me/davronbek_dev)
[Website](https://davronbek.dev)
