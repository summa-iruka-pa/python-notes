
## **1. Strings in Python**

### **Definition**

A **string** is a sequence of characters enclosed in **single quotes (' ')**, **double quotes (" ")**, or **triple quotes (''' ''' / """ """)**.

```python
s1 = 'Hello'
s2 = "World"
s3 = '''This is 
a multiline string'''
```

### **Key Points**

* Strings are **immutable** (cannot be changed after creation).
* Strings support **indexing** and **slicing**.
* Strings can be **concatenated** using `+` and **repeated** using `*`.

---

## **2. Indexing in Strings**

Indexing means accessing characters in a string using their **position number**.

| Type                  | Description                        | Example              | Output |
| --------------------- | ---------------------------------- | -------------------- | ------ |
| **Positive Indexing** | Starts from **0** (left to right)  | `s = 'Python'; s[0]` | `'P'`  |
| **Negative Indexing** | Starts from **-1** (right to left) | `s[-1]`              | `'n'`  |

```python
s = "Python"
print(s[0])   # P
print(s[5])   # n
print(s[-1])  # n
print(s[-6])  # P
```

---

## **3. Slicing in Strings**

Slicing extracts a substring using the **[start : end : step]** syntax.

### **Syntax**

```python
string[start:end:step]
```

### **Rules**

* **Start** → index to begin (included)
* **End** → index to stop (excluded)
* **Step** → gap between characters (default = 1)

### **Examples**

```python
s = "Python Programming"

print(s[0:6])      # 'Python' → from 0 to 5
print(s[:6])       # 'Python' → start defaults to 0
print(s[7:])       # 'Programming' → till the end
print(s[::2])      # 'Pto rgamn' → step = 2
print(s[::-1])     # 'gnimmargorP nohtyP' → reversed
```

---

## **4. String Methods**

Python provides many built-in **string methods** for manipulation and checking.
Here are the most important ones grouped by use case:

---

### **A. Case Conversion**

| Method         | Description                   | Example                 | Output          |
| -------------- | ----------------------------- | ----------------------- | --------------- |
| `upper()`      | Converts to uppercase         | `'python'.upper()`      | `'PYTHON'`      |
| `lower()`      | Converts to lowercase         | `'PyThOn'.lower()`      | `'python'`      |
| `title()`      | Capitalizes each word         | `'hello world'.title()` | `'Hello World'` |
| `capitalize()` | Capitalizes first letter only | `'python'.capitalize()` | `'Python'`      |
| `swapcase()`   | Swaps cases                   | `'PyThOn'.swapcase()`   | `'pYtHoN'`      |

---

### **B. Searching and Replacing**

| Method              | Description                                           | Example                                    | Output           |
| ------------------- | ----------------------------------------------------- | ------------------------------------------ | ---------------- |
| `find(sub)`         | Returns index of first occurrence, or -1 if not found | `'hello'.find('e')`                        | `1`              |
| `rfind(sub)`        | Returns index of last occurrence                      | `'hello'.rfind('l')`                       | `3`              |
| `index(sub)`        | Like `find()` but raises error if not found           | `'hello'.index('o')`                       | `4`              |
| `replace(old, new)` | Replace substring                                     | `'hello world'.replace('world', 'Python')` | `'hello Python'` |

---

### **C. Checking Type or Content**

| Method               | Description                               | Example                    | Output |
| -------------------- | ----------------------------------------- | -------------------------- | ------ |
| `isalpha()`          | True if all chars are alphabets           | `'abc'.isalpha()`          | `True` |
| `isdigit()`          | True if all chars are digits              | `'123'.isdigit()`          | `True` |
| `isalnum()`          | True if all chars are alphanumeric        | `'abc123'.isalnum()`       | `True` |
| `isspace()`          | True if only spaces                       | `'   '.isspace()`          | `True` |
| `startswith(prefix)` | Checks if string starts with given prefix | `'hello'.startswith('he')` | `True` |
| `endswith(suffix)`   | Checks if string ends with given suffix   | `'hello'.endswith('lo')`   | `True` |

---

### **D. Splitting and Joining**

| Method       | Description                            | Example                   | Output            |
| ------------ | -------------------------------------- | ------------------------- | ----------------- |
| `split()`    | Splits string by spaces (returns list) | `'a b c'.split()`         | `['a', 'b', 'c']` |
| `split(',')` | Splits by a specific separator         | `'a,b,c'.split(',')`      | `['a', 'b', 'c']` |
| `join(list)` | Joins list elements into one string    | `'-'.join(['a','b','c'])` | `'a-b-c'`         |

---

### **E. Trimming and Alignment**

| Method                    | Description                     | Example               | Output    |
| ------------------------- | ------------------------------- | --------------------- | --------- |
| `strip()`                 | Removes leading/trailing spaces | `'  hello  '.strip()` | `'hello'` |
| `lstrip()`                | Removes spaces from left        | `'  hello'.lstrip()`  | `'hello'` |
| `rstrip()`                | Removes spaces from right       | `'hello  '.rstrip()`  | `'hello'` |
| `center(width, fillchar)` | Centers the string              | `'hi'.center(5,'*')`  | `'*hi**'` |
| `ljust(width)`            | Left align                      | `'hi'.ljust(5,'-')`   | `'hi---'` |
| `rjust(width)`            | Right align                     | `'hi'.rjust(5,'-')`   | `'---hi'` |

---

## **5. String Formatting**

There are three main ways to format strings:

---

### **A. Using `f-Strings` (Python 3.6+)**

Easiest and fastest method — variables are embedded directly using `{}`.

```python
name = "Balaji"
age = 21
print(f"My name is {name} and I am {age} years old.")
```

**Output:**

```
My name is Balaji and I am 21 years old.
```

**With Expressions:**

```python
print(f"Next year I’ll be {age + 1}")
# Next year I’ll be 22
```

**Formatting Numbers:**

```python
pi = 3.1415926
print(f"Pi rounded to 2 decimals: {pi:.2f}")
# Pi rounded to 2 decimals: 3.14
```

---

### **B. Using `str.format()`**

Older but still widely used.

```python
name = "Balaji"
age = 21
print("My name is {} and I am {} years old.".format(name, age))
print("My name is {0} and I am {1} years old.".format(name, age))
print("My name is {n} and I am {a} years old.".format(n=name, a=age))
```

---

### **C. Using `%` Formatting (C-style)**

Older method, not recommended for new code but still seen in legacy projects.

```python
name = "Balaji"
age = 21
print("My name is %s and I am %d years old." % (name, age))
```

---

## **6. Summary Table**

| Concept        | Syntax / Method      | Description                  |
| -------------- | -------------------- | ---------------------------- |
| Indexing       | `s[i]`               | Access character by position |
| Slicing        | `s[start:end:step]`  | Extract substring            |
| Reverse string | `s[::-1]`            | Returns reversed string      |
| String join    | `sep.join(list)`     | Joins list into string       |
| String split   | `s.split(delimiter)` | Splits into list             |
| f-Strings      | `f"{variable}"`      | Modern, clean formatting     |
| `.format()`    | `"{}".format(val)`   | Older formatting method      |
| `%` formatting | `"%.2f" % val`       | Legacy C-style formatting    |

