# ✅ **1. Data Types & Variables (Detailed)**

### 📌 Variables – *How it works*

* A **variable** is just a **name (label)** that points to some data stored in memory.
* When you write:

  ```python
  x = 10
  ```

  * Python creates an **integer object `10`** in memory.
  * Then it binds the **name `x`** to that object.
* You can change what `x` points to:

  ```python
  x = 10
  x = "Balaji"
  ```

  Here, first `x` referred to an integer. After reassignment, it refers to a string.

⚡ Python is **dynamically typed**, meaning you don’t have to declare the type — it’s decided at runtime.

---

### 📌 Numbers – *How they work*

1. **Integers (`int`)**

   * Whole numbers without decimals.
   * Python can handle **very large integers** (no fixed size like C/Java).
   * Example:

     ```python
     a = 999999999999999
     ```

2. **Floats (`float`)**

   * Decimal numbers, stored in **64-bit IEEE 754 format**.
   * Can lose precision for very long decimals:

     ```python
     print(0.1 + 0.2)   # 0.30000000000000004 (approximation)
     ```

3. **Complex numbers (`complex`)**

   * Written as `real + imag j`
   * Used in scientific calculations, signal processing.
   * Example:

     ```python
     c = 2 + 3j
     print(c.real)  # 2.0
     print(c.imag)  # 3.0
     ```

---

### 📌 Strings – *How they work*

* A string is a **sequence of Unicode characters**.
* Internally, Python stores them as an array of characters.
* **Immutability:** Once created, strings cannot be changed. Any operation creates a new string.

Examples:

```python
s = "Python"
print(s.upper())   # new string "PYTHON" created
print(s)           # original "Python" still exists
```

**Slicing:**
Works like cutting out a portion using index positions:

```python
s = "Hello World"
print(s[0:5])  # from index 0 to 4 → "Hello"
print(s[-5:])  # last 5 chars → "World"
```

**Formatting (f-strings):**

```python
name = "Balaji"
age = 20
print(f"My name is {name} and I am {age} years old.")
```

👉 Python replaces `{name}` and `{age}` with their values.

---

### 📌 Booleans – *How they work*

* Only **two values:** `True` and `False`.
* Internally, they are just **subclasses of integers** (`True == 1`, `False == 0`).

```python
print(True + True)   # 2
print(False + 5)     # 5
```

* Used in **conditions and logic.**

---

### 📌 Type Casting – *How it works*

* Means **converting one data type into another.**
* Example:

```python
x = "100"
y = int(x)    # string → integer
z = float(x)  # string → float
```

* If conversion is **not possible**, Python raises an error:

```python
int("hello")   # ❌ ValueError
```

---

🔑 **Summary of how it works:**

* Variables are **labels** pointing to objects in memory.
* Numbers are stored in **different numeric formats**.
* Strings are **immutable sequences** of characters.
* Booleans are **just special integers**.
* Type casting changes how Python interprets a value.

---
