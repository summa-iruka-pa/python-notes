

# 🔹 **Modules in Python**

* A **module** is simply a Python file (`.py`) that contains variables, functions, and classes.
* Purpose: Reusability, better organization of code.

### Example:

**math\_utils.py**

```python
def add(a, b):
    return a + b

def sub(a, b):
    return a - b
```

**main.py**

```python
import math_utils

print(math_utils.add(10, 5))  # 15
print(math_utils.sub(10, 5))  # 5
```

---

# 🔹 **Importing Modules**

You can import in several ways:

```python
import module_name          # full import
from module_name import fn  # specific function
from module_name import *   # import all (not recommended)
import module_name as alias # alias for shorter access
```

Example:

```python
import math
print(math.sqrt(16))  # 4.0

from math import sqrt
print(sqrt(25))  # 5.0

import math as m
print(m.pi)  # 3.141592653589793
```

---

# 🔹 **Packages in Python**

* A **package** is a collection of modules in a directory with an `__init__.py` file.
* Directory structure:

```
my_package/
    __init__.py
    module1.py
    module2.py
```

Example:
**my\_package/module1.py**

```python
def greet():
    return "Hello from module1"
```

**main.py**

```python
from my_package import module1

print(module1.greet())  # Hello from module1
```

---

# 🔹 **`__name__ == "__main__"`**

This is used to control the **execution flow** when a module is:

* **Run directly** → `__name__` becomes `"__main__"`.
* **Imported as a module** → `__name__` becomes the module’s name.

### Example:

**calculator.py**

```python
def add(a, b):
    return a + b

if __name__ == "__main__":
    # This runs only if executed directly
    print("Running calculator directly")
    print(add(2, 3))
```

**main.py**

```python
import calculator

print(calculator.add(10, 5))
```

✅ Output if you run **calculator.py** directly:

```
Running calculator directly
5
```

✅ Output if you run **main.py**:

```
15
```

👉 Notice: `"Running calculator directly"` did **not** execute when imported.

---

# 🔹 **Why use `if __name__ == "__main__":`?**

1. Prevents unwanted code execution when imported.
2. Helps keep code modular & reusable.
3. Useful for testing or running modules independently.

---

✨ In short:

* **Module** → single `.py` file with code.
* **Package** → folder with multiple modules + `__init__.py`.
* **import** → brings in code.
* **`__name__ == "__main__"`** → ensures some code runs only when executed directly, not on import.

