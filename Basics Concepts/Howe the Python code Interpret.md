
# ⚡ **How Python Code is Interpreted**

When you run a Python program like:

```bash
python myscript.py
```

Here’s what happens behind the scenes:

---

## 🌀 **1. Source Code**

* You write a program in a `.py` file:

  ```python
  print("Hello Balaji")
  ```

---

## 🌀 **2. Compilation to Bytecode**

* Python is **not purely interpreted** — first it **compiles your source code into bytecode**.
* Bytecode is a **low-level, platform-independent representation** of your program.
* Example:

  * Code: `print("Hello")`
  * Bytecode: `LOAD_GLOBAL 0 (print)` → `LOAD_CONST 1 ('Hello')` → `CALL_FUNCTION 1`
* Python stores compiled bytecode in `.pyc` files inside the `__pycache__` folder for faster reuse.

---

## 🌀 **3. Python Virtual Machine (PVM)**

* The **PVM** is the actual **interpreter** inside Python.
* It takes bytecode and **executes instructions one by one**.
* Acts as a **loop (fetch–decode–execute)**:

  1. Fetch next bytecode instruction.
  2. Decode it (figure out what it means).
  3. Execute (do the action like add, compare, print, call function).

---

## 🌀 **4. Runtime Environment**

* While executing, Python needs:

  * **Memory management** (heap for objects, stack for function calls).
  * **Garbage collector** (removes unused objects).
  * **Built-in libraries** (math, os, sys…).
* Example:

  ```python
  x = 10
  y = 20
  print(x + y)
  ```

  Steps internally:

  1. Create integer objects `10` and `20`.
  2. Store references in variables `x`, `y`.
  3. Execute `BINARY_ADD` (bytecode for addition).
  4. Call `print()` with result.

---

# 📌 **Visual Flow of Python Interpretation**

```
 Source Code (.py)
        │
        ▼
 Compiler (in CPython)
        │
        ▼
   Bytecode (.pyc)
        │
        ▼
 Python Virtual Machine (PVM)
        │
        ▼
 Runtime Execution (memory, I/O, OS)
```

---

# ⚡ **Key Notes**

1. **Python is interpreted + compiled**:

   * Compiled → Bytecode
   * Interpreted → Bytecode executed by PVM
2. **Platform independent** → Bytecode runs on any system with Python installed.
3. **Slow compared to C** → Because PVM executes instructions step by step.
4. **Other implementations exist**:

   * **CPython** → Default (C language based).
   * **PyPy** → Uses JIT (Just-In-Time compiler) → faster.
   * **Jython** → Runs on JVM.
   * **IronPython** → Runs on .NET.

