
# Synchronization Basics

## 1. **Why Synchronization is Needed**

When multiple **threads** (or processes) access the same **shared resource** (like a global variable, file, or database), their execution order is **not guaranteed**.

* The OS scheduler decides *when each thread runs*.
* If two threads modify the same data at the same time → **data corruption or inconsistent results**.

This is called a **Race Condition**.

---

## 2. **Race Condition Explained**

A **race condition** occurs when:

1. **Thread A** reads a value.
2. **Thread B** reads the same value.
3. Both update it and write it back.

👉 The second write **overwrites** the first one, losing data.

### Example:

```python
import threading

counter = 0

def increment():
    global counter
    for _ in range(1000000):
        counter += 1   # Not atomic! (unsafe)
        
t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()
t1.join()
t2.join()

print("Final counter:", counter)
```

**Expected result**: `2000000`
**Possible result**: `1,500,000` or `1,900,000` (random)

👉 Because `counter += 1` is **not atomic**:

* Internally, it does: `load → add → store`.
* If threads interleave between these steps, data is lost.

---

## 3. **How Synchronization Fixes It**

### (a) **Lock (Mutex)**

A **Lock** ensures only **one thread** enters the “critical section” at a time.

```python
import threading

counter = 0
lock = threading.Lock()

def increment():
    global counter
    for _ in range(1000000):
        with lock:         # Critical section
            counter += 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t1.start(); t2.start()
t1.join(); t2.join()

print("Final counter:", counter)   # Always 2000000
```

🔑 **Rule**: Use locks when multiple threads **write** to shared resources.

---

### (b) **Semaphore**

A **Semaphore** is like a lock, but instead of just 1 thread, it allows **N threads** to access a resource at once.

* Example: A database that allows only **3 connections** at a time.

```python
import threading, time

semaphore = threading.Semaphore(3)

def db_task(task_id):
    with semaphore:
        print(f"Task {task_id} accessing DB")
        time.sleep(2)
        print(f"Task {task_id} done")

for i in range(6):
    threading.Thread(target=db_task, args=(i,)).start()
```

👉 Only **3 threads** will run at once. Others will wait.

---

### (c) **Queue**

Instead of sharing data directly (risking corruption), threads/processes can **communicate via a queue**.

* Queues are **thread/process-safe** (internally use locks).
* Common in **Producer–Consumer problems**.

Example:

```python
import threading, queue, time

q = queue.Queue()

def producer():
    for i in range(5):
        print(f"Producing {i}")
        q.put(i)
        time.sleep(1)

def consumer():
    while True:
        item = q.get()
        print(f"Consuming {item}")
        q.task_done()

threading.Thread(target=producer).start()
threading.Thread(target=consumer, daemon=True).start()
q.join()
```

👉 The queue ensures **safe communication** between producer and consumer threads.

---

## 4. **Without Synchronization**

* Results may be inconsistent.
* Bugs are often **random** and **hard to reproduce**.
* Especially bad in parallel processing because timing changes every run.

---

## 5. **With Synchronization**

* Locks, Semaphores, and Queues make execution **predictable**.
* Ensure **data consistency**.
* May reduce performance (since threads sometimes wait), but necessary for **correctness**.

---

✅ **In summary**:

* **Race condition** = multiple threads writing shared data → corruption.
* **Lock** = only 1 thread enters critical section.
* **Semaphore** = limited number of threads allowed.
* **Queue** = safe way for threads/processes to share data.
