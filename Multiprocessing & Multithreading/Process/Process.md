
# 🔹 1. General Definition

A **process** is simply a **program in execution**.

* A program is just code (like `python app.py`).
* A process is that code running, with all the resources it needs.

👉 Example: When you double-click on Chrome, you start a **process**. If you open 3 Chrome windows, you actually start **multiple processes**.

---

# 🔹 2. What a Process Contains

Every process has:

1. **Memory space** 🧠

   * Code section → instructions to run.
   * Data section → global variables.
   * Heap → dynamically allocated memory (objects, lists, etc.).
   * Stack → function calls, local variables.

2. **Resources** 📦

   * File handles (open files).
   * Network sockets.
   * Devices.

3. **Execution context** ⚙️

   * Program Counter (which line of code is being executed).
   * CPU registers (temporary data).
   * Process ID (PID) given by OS.

👉 All of this together is called the **Process Control Block (PCB)** in operating systems.

---

# 🔹 3. Properties of a Process

* **Independent**: Each process has its own private memory.
* **Isolation**: One process normally can’t touch another’s memory (prevents crashes & security issues).
* **Context switching**: The OS can pause one process and run another, saving/restoring its state.
* **Concurrency**: Multiple processes can run “at the same time” (with scheduling).
* **Parallelism**: On a multi-core CPU, processes can actually run simultaneously.

---

# 🔹 4. Processes in Python

When you run:

```bash
python script.py
```

* The OS creates a **Python process**.
* Inside that process, Python runs your code.
* By default → one **main thread** runs.
* You can use the `multiprocessing` module to create new processes.

### Example

```python
import multiprocessing
import os

def worker():
    print("Worker process ID:", os.getpid())

if __name__ == "__main__":
    p = multiprocessing.Process(target=worker)
    p.start()
    p.join()
```

👉 This creates **two processes**:

* The main Python process.
* A child worker process.

Each process has its own memory → they don’t share variables unless you use **IPC (inter-process communication)** like `multiprocessing.Queue`.

---

# 🔹 5. Real-World Analogy

* **Process = House 🏠** → self-contained, has its own kitchen, bathroom, furniture (memory, resources).
* **Thread = Person 👨‍🍳** inside the house → uses shared kitchen/resources.
* One house cannot directly use another house’s kitchen (process isolation).

---

✅ **In short:**
A **process is a running program**, with its own memory space, resources, and execution state.

* In Python: running a `.py` file starts a process.
* Multiple processes don’t share memory by default (unlike threads).
---

Do you want me to also explain **difference between process and program** (since many people confuse them)?
