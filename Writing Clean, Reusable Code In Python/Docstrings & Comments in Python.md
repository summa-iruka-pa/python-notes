
## 🔹 1. What are Comments?

* **Comments** are lines ignored by Python (they don’t affect execution).
* Purpose → help *developers* understand the code.
* Types:

  * **Single-line comments** → start with `#`.
  * **Multi-line comments** → use triple quotes (`'''` or `"""`), but in Python these are actually just strings, not official comments (commonly used for docstrings).

✅ Rule of thumb:

* Use comments to explain **why** code is written a certain way, not just **what** the code is doing (the code itself should be self-explanatory if written well).

### Example:

```python
# Single-line comment
x = 10  # This stores the user's age

# Multi-line comment (not used often for production)
'''
This is a sample multi-line comment.
It can be used for temporary explanations.
But for functions/classes, use docstrings instead.
'''
```

---

## 🔹 2. What are Docstrings?

* **Docstrings** = Documentation Strings.
* Special type of string placed inside functions, classes, or modules to explain **what they do**.
* Defined using triple quotes (`""" """`).
* Unlike comments, docstrings are stored in the function/class `.__doc__` attribute and can be accessed programmatically (e.g., `help(function_name)`).

---

### 3. Docstring in a Function

```python
def factorial(n):
    """
    Calculate the factorial of a number.

    Parameters:
        n (int): Non-negative integer

    Returns:
        int: Factorial of n
    """
    if n == 0:
        return 1
    return n * factorial(n-1)
```

➡️ Here:

* `""" ... """` is the **docstring**.
* It explains:

  * **What** the function does (calculate factorial).
  * **Parameters** (expected inputs).
  * **Returns** (output type).

📌 Accessing the docstring:

```python
print(factorial.__doc__)
help(factorial)
```

---

### 4. Docstring in a Class

```python
class Student:
    """
    A class to represent a student.

    Attributes:
        name (str): The student's name
        age (int): The student's age
    """

    def __init__(self, name, age):
        """
        Initialize a new Student object.
        
        Args:
            name (str): Name of the student
            age (int): Age of the student
        """
        self.name = name
        self.age = age
```

📌 You can later do:

```python
help(Student)
```

and Python will show you the class documentation.

---

### 5. Docstring in a Module (File-Level)

At the top of a Python file, you can add a module-level docstring:

```python
"""
student_module.py

This module contains classes and functions related to student management.
It includes:
- Student class
- Utility functions for handling student records
"""
```

---

### 6. Why Use Docstrings & Comments?

✅ **Comments** → explain tricky logic, reasons, or exceptions.
✅ **Docstrings** → provide *official documentation* for your code.

* Makes it easier for **others** (and your future self) to understand your code.
* Helpful for **auto-documentation tools** like Sphinx or MkDocs.
* Many companies **check docstrings** to see if you write production-quality code.

---

### 7. Best Practices

* Use **docstrings** for modules, classes, and functions.
* Use **comments** for complex logic inside code.
* Don’t over-comment obvious code.
* Follow **PEP 257** (Python’s docstring conventions).

---

✅ **In short**:

* **Comments** = for humans, explain *why*.
* **Docstrings** = for both humans & tools, explain *what*.

