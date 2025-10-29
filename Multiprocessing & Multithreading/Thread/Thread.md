
# 🔹 1. What is a Thread?

* A **thread** is the smallest unit of execution within a **process**.
* Every program (process) can have:

  * **One thread** → called *single-threaded* (default in Python).
  * **Multiple threads** → called *multi-threaded*.

👉 Think of a **process as a house** and **threads as people living inside it**.
They share the same kitchen, living room (memory), but each person can do their own tasks independently.

---

# 🔹 2. Key Characteristics of Threads

* **Lightweight** → creating a thread is cheaper than creating a process.
* **Shared memory** → all threads in a process can access the same global variables, files, and resources.
* **Independent execution** → each thread has its own call stack, program counter, and local variables.
* **Faster communication** than processes, since they don’t need IPC.

---

# 🔹 3. Threads in Python

Python has a built-in `threading` module.

### Example: Basic Thread

```python
import threading

def task():
    print("Thread is running")

# Create a thread
t = threading.Thread(target=task)

# Start the thread
t.start()

# Wait for the thread to finish
t.join()
```

👉 `start()` → begins execution in a separate thread.
👉 `join()` → waits until the thread finishes.

---

# 🔹 4. Why Use Threads?

1. **I/O-bound tasks**

   * Example: downloading files, reading from a database, handling network requests.
   * While one thread waits for input/output, others can keep working.

2. **Responsiveness**

   * GUI programs (like browsers, games) use threads: one thread handles UI, another handles background tasks.

3. **Efficiency**

   * Threads use less memory than processes.

---

# 🔹 5. The Problem with Threads

Since threads share memory, you can run into issues:

### ⚠️ Race Condition

When two threads modify the same data at the same time.
Example: two ATM transactions withdrawing money at once.

```python
import threading

balance = 0

def deposit():
    global balance
    for _ in range(1000000):
        balance += 1  # Race condition here

t1 = threading.Thread(target=deposit)
t2 = threading.Thread(target=deposit)

t1.start(); t2.start()
t1.join(); t2.join()

print("Final balance:", balance)
```

❌ The result may not be `2,000,000` because both threads update `balance` at the same time.

---

# 🔹 6. Fixing with Locks

```python
import threading

balance = 0
lock = threading.Lock()

def deposit():
    global balance
    for _ in range(1000000):
        with lock:   # Only one thread at a time
            balance += 1

t1 = threading.Thread(target=deposit)
t2 = threading.Thread(target=deposit)

t1.start(); t2.start()
t1.join(); t2.join()

print("Final balance:", balance)
```

✅ Now the result will always be correct.

---

# 🔹 7. Threads vs Processes

| Feature  | Threads (in same process) | Processes (separate programs) |
| -------- | ------------------------- | ----------------------------- |
| Memory   | Shared                    | Separate                      |
| Creation | Lightweight, fast         | Heavy, slower                 |
| Safety   | Risk of race conditions   | Safer (no shared memory)      |
| Best for | I/O-bound tasks           | CPU-bound tasks               |

---