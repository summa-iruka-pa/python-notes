
# CPU-bound vs I/O-bound (Detailed)

## 🔹 1. CPU-bound Tasks

A **CPU-bound task** is one where the program spends most of its time **doing heavy calculations**.

* These tasks keep the **CPU busy** without much waiting.
* Examples:

  * Finding large prime numbers
  * Image/video processing
  * Machine learning model training
  * Encryption/decryption

👉 Problem in Python:
Because of the **GIL (Global Interpreter Lock)**, only **one thread** can execute Python bytecode at a time, even on multi-core CPUs.

* If you try to use **threads** for CPU-heavy tasks, only one thread will run at a time (others just wait).
* You won’t get a speed-up, only extra overhead.

👉 Solution:
Use **multiprocessing**:

* Each process runs in a separate memory space.
* Each process has its **own GIL**.
* OS schedules processes across multiple CPU cores.
* This achieves **true parallelism** for CPU tasks.

### Example:

```python
from multiprocessing import Pool
import math

def cpu_task(n):
    return sum([math.sqrt(i) for i in range(10_0000)])

if __name__ == "__main__":
    with Pool(processes=4) as pool:   # 4 cores
        results = pool.map(cpu_task, range(4))
    print(results)
```

👉 Here, multiple processes will run **truly in parallel**, using multiple CPU cores.

---

## 🔹 2. I/O-bound Tasks

An **I/O-bound task** is one where the program spends most of its time **waiting** for something external.

* Examples:

  * Reading/writing to disk
  * Making API calls
  * Downloading files
  * Querying a database

👉 Observation:
While the program is waiting for I/O, the **CPU is idle**.

* Python’s **threads** are very useful here.
* When one thread waits for I/O, the GIL is **released**, allowing another thread to run.
* You can overlap I/O operations with threading.

👉 Alternative: **asyncio**

* For large numbers of I/O tasks (like thousands of requests), `asyncio` with `async/await` is more efficient than threads.
* It avoids the overhead of creating many threads.

### Example:

```python
import threading
import requests

def download_file(url):
    resp = requests.get(url)
    print(f"Downloaded {url} ({len(resp.content)} bytes)")

urls = ["https://www.example.com"] * 5
threads = [threading.Thread(target=download_file, args=(u,)) for u in urls]

for t in threads: t.start()
for t in threads: t.join()
```

👉 Threads work great here because while one thread waits for the network, others can continue.

---

## ✅ Quick Analogy

Imagine a **restaurant kitchen** 🍴:

* **CPU-bound = cooking heavy dishes**

  * Only **one cook (thread)** can use the stove (GIL) at a time.
  * To scale up, you need **multiple kitchens (processes)**.

* **I/O-bound = waiting for deliveries**

  * While one cook waits for groceries to arrive, another can chop vegetables.
  * Threads are fine here — they can take turns without blocking each other.

---

## 🔹 3. Rule of Thumb

* If your program is **CPU-heavy** → use **multiprocessing**.
* If your program is **I/O-heavy** → use **multithreading** or **asyncio**.
* Always remember: the **GIL only blocks CPU-bound parallelism** in threads, but **does not block I/O-bound concurrency**.

---