
# 📘 String Formatting in Python

String formatting allows us to **insert variables, values, or expressions into strings** in a clean and flexible way.
Python provides multiple methods for formatting strings:

---

## 🔹 1. **Concatenation (`+`)**

* The simplest method, but not efficient for large strings.

```python
name = "Balaji"
age = 20
print("My name is " + name + " and I am " + str(age) + " years old.")
```

---

## 🔹 2. **Old Style Formatting (`%` Operator)**

* Uses placeholders (`%s`, `%d`, `%f`).

```python
name = "Balaji"
age = 20
print("My name is %s and I am %d years old." % (name, age))
```

📌 **Placeholders**:

* `%s` → string
* `%d` → integer
* `%f` → float (default 6 decimal places, can specify precision like `%.2f`)

Example:

```python
pi = 3.14159
print("Value of pi: %.2f" % pi)   # Value of pi: 3.14
```

---

## 🔹 3. **`str.format()` Method**

Introduced in Python 3, more powerful than `%`.

### Basic Usage

```python
name = "Balaji"
age = 20
print("My name is {} and I am {} years old.".format(name, age))
```

### Positional Indexing

```python
print("My name is {0} and I am {1} years old. {0} loves Python.".format("Balaji", 20))
```

### Named Placeholders

```python
print("My name is {name} and I am {age} years old.".format(name="Balaji", age=20))
```

### Formatting Numbers

```python
pi = 3.14159
print("Pi = {:.2f}".format(pi))      # 2 decimal places
print("Binary: {0:b}, Hex: {0:x}".format(25))  # Binary and Hex
```

---

## 🔹 4. **f-Strings (Formatted String Literals) \[Python 3.6+]**

* Most modern & recommended method.
* Variables/expressions can be embedded directly inside `{}`.

```python
name = "Balaji"
age = 20
print(f"My name is {name} and I am {age} years old.")
```

### Expressions inside f-Strings

```python
print(f"Next year I will be {age + 1}.")
```

### Formatting Numbers

```python
pi = 3.14159
print(f"Pi rounded: {pi:.2f}")   # Pi rounded: 3.14
print(f"Binary of 25: {25:b}")   # Binary of 25: 11001
```

### Alignment and Width

```python
print(f"{'Python':<10}")   # Left align
print(f"{'Python':>10}")   # Right align
print(f"{'Python':^10}")   # Center align
```

---

## 🔹 5. **Template Strings (`string.Template`)**

* Useful when working with **user input** (safer than f-strings).

```python
from string import Template

t = Template("Hello, $name! You are $age years old.")
print(t.substitute(name="Balaji", age=20))
```

---

# 📌 Common String Formatting Options

| Specifier / Method | Meaning               | Example                                   |
| ------------------ | --------------------- | ----------------------------------------- |
| `{}`               | Default placeholder   | `"{}, {}".format("A", "B")` → A, B        |
| `{0}, {1}`         | Positional            | `"{0}, {1}".format("A", "B")` → A, B      |
| `{name}`           | Named                 | `"{name}".format(name="Balaji")` → Balaji |
| `:.2f`             | Float with 2 decimals | `f"{3.14159:.2f}"` → 3.14                 |
| `:d`               | Integer               | `f"{10:d}"` → 10                          |
| `:b`               | Binary                | `f"{10:b}"` → 1010                        |
| `:x`               | Hexadecimal           | `f"{255:x}"` → ff                         |
| `:o`               | Octal                 | `f"{10:o}"` → 12                          |
| `:<10`             | Left align            | `f"{'Hi':<10}"` → `Hi        `            |
| `:>10`             | Right align           | `f"{'Hi':>10}"` → `        Hi`            |
| `:^10`             | Center align          | `f"{'Hi':^10}"` → `    Hi    `            |

---

# ✅ Summary

* **Concatenation (`+`)** → Simple but not efficient.
* **`%` formatting** → Old, still used in some codebases.
* **`str.format()`** → Flexible, allows positional & named placeholders.
* **f-Strings** → Clean, fast, modern, allows inline expressions (Best choice in Python 3.6+).
* **Template Strings** → Safe for user input.

