
## 1. **Compile Time**

* **Definition:** The phase when your code is **translated into another form** (machine code, bytecode, etc.) **before execution**.
* This is when the computer checks **syntax, structure, and rules**.
* Errors that happen here are called **compile-time errors** (e.g., syntax errors, missing variables, type mismatches in some languages).

👉 **In Python**

* Python is an **interpreted language** (not purely compiled like C/C++).
* But internally, Python **does compile your `.py` code into bytecode** (`.pyc` files).
* This bytecode is then executed by the **Python Virtual Machine (PVM)**.
* Example:

  ```python
  x = 10
  print(x
  ```

  ❌ Missing `)` → **Compile-time error (SyntaxError)**.
  Python won’t even start running.

---

## 📌 2. **Runtime**

* **Definition:** The phase when the program is **actually running** (executing instructions line by line).
* At this stage, your code interacts with **memory, CPU, input/output devices, and the operating system**.
* Errors that occur here are **runtime errors** (e.g., division by zero, accessing a missing file, wrong index in a list).

👉 **In Python**

```python
a = 10
b = 0
print(a / b)   # ❌ ZeroDivisionError at runtime
```

Here, the syntax is correct (so compile-time passed),
but during execution, dividing by zero **crashed the program** → runtime error.

---

# ⚡ **How They Work (Behind the Scenes)**

### 🔹 Compile Time

1. Parser checks code for **syntax**.
2. Python converts `.py` file into **bytecode (`.pyc`)**.
3. If syntax is invalid → error immediately, program won’t run.

### 🔹 Runtime

1. Python’s **PVM** (interpreter) executes bytecode line by line.
2. Memory is allocated for variables and objects.
3. Functions, loops, and conditions execute dynamically.
4. If unexpected situation occurs → **exception is raised** (runtime error).

---

# 📌 **Examples**

### ✅ Compile-time error (syntax error):

```python
if True
    print("Hello")
```

❌ Missing `:` → Python refuses to run.

---

### ✅ Runtime error:

```python
numbers = [1, 2, 3]
print(numbers[5])   # ❌ IndexError (list index out of range)
```

Syntax is fine, program starts, but fails **during execution**.

---

# ⚡ **Summary Table**

| Aspect          | Compile Time                    | Runtime                                          |
| --------------- | ------------------------------- | ------------------------------------------------ |
| When it happens | Before execution                | During execution                                 |
| Checked for     | Syntax & structural correctness | Logic, memory, input/output issues               |
| Errors          | SyntaxError, IndentationError   | ZeroDivisionError, FileNotFoundError, IndexError |
| In Python       | Code → Bytecode (`.pyc`)        | Bytecode → Executed by PVM                       |

---

👉 So bro, **compile time = code check & translate phase**,
**runtime = actual execution phase**.
