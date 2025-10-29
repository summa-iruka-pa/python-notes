
## 🔹 Best Practices for Writing Clean, Reusable Code

### 1. **Follow PEP8 Coding Standards**

* **PEP8** is the official style guide for Python.
* It ensures code looks consistent and readable across projects.
* Key rules:

  * Use 4 spaces for indentation.
  * Line length ≤ 79 characters.
  * Use snake\_case for variables and functions.
  * Use PascalCase for class names.
  * Keep imports at the top.
* Example:

  ```python
  # Good
  def calculate_area(radius):
      return 3.14 * radius ** 2

  # Bad
  def CalArea(R):
      return 3.14*R**2
  ```

---

### 2. **Meaningful Variable & Function Names**

* Code should be self-explanatory.
* Avoid names like `x`, `temp1`, `foo`.
* Use descriptive names.
* Example:

  ```python
  # Good
  def get_student_average(marks):
      return sum(marks) / len(marks)

  # Bad
  def func(a):
      return sum(a) / len(a)
  ```

---

### 3. **DRY Principle (Don’t Repeat Yourself)**

* Repeated code is hard to maintain and prone to bugs.
* Write reusable functions or classes instead of copy-pasting code.
* Example:

  ```python
  # Bad: repeated calculation
  area1 = 3.14 * r1**2
  area2 = 3.14 * r2**2

  # Good: DRY
  def circle_area(radius):
      return 3.14 * radius**2

  area1 = circle_area(r1)
  area2 = circle_area(r2)
  ```

---

### 4. **Functions Should Do One Task Only**

* A function should have **one clear responsibility**.
* Easier to test, debug, and reuse.
* Example:

  ```python
  # Bad: function does too many things
  def process_data(data):
      cleaned = [d.strip() for d in data]
      avg = sum(map(int, cleaned)) / len(cleaned)
      print(f"Average: {avg}")

  # Good: split into smaller tasks
  def clean_data(data):
      return [d.strip() for d in data]

  def calculate_average(numbers):
      return sum(numbers) / len(numbers)

  def print_average(avg):
      print(f"Average: {avg}")
  ```

---

### 5. **Modular Code (Break into Small Files & Functions)**

* Instead of one giant file, split code into **modules** and **packages**.
* Example project structure:

  ```
  project/
  ├── main.py
  ├── utils.py
  ├── models/
  │   ├── student.py
  │   ├── teacher.py
  └── tests/
      └── test_student.py
  ```
* This makes it **scalable** and **maintainable**.

---

### 6. **Use Docstrings & Comments**

* **Docstring**: Explains what a function/class/module does.
* **Comments**: Explain *why* something is written, not *what*.
* Example:

  ```python
  def factorial(n):
      """
      Calculate factorial of a number.

      Parameters:
          n (int): Non-negative integer

      Returns:
          int: factorial of n
      """
      if n == 0:
          return 1
      return n * factorial(n-1)
  ```

---

### 7. **Logging Instead of Print (logging module)**

* `print()` is only for debugging, not for production.
* Use `logging` for better control over messages (info, warning, error).
* Example:

  ```python
  import logging

  logging.basicConfig(level=logging.INFO)

  logging.info("Program started")
  logging.warning("Low disk space")
  logging.error("File not found")
  ```

---

### 8. **Unit Testing (unittest, pytest)**

* Testing ensures code works as expected and prevents bugs in future changes.
* `unittest` (built-in) and `pytest` (popular) are testing frameworks.
* Example using `unittest`:

  ```python
  import unittest

  def add(a, b):
      return a + b

  class TestMath(unittest.TestCase):
      def test_add(self):
          self.assertEqual(add(2, 3), 5)
          self.assertEqual(add(-1, 1), 0)

  if __name__ == "__main__":
      unittest.main()
  ```

---

### 9. **Version Control Basics (Git/GitHub)**

* Helps track changes, collaborate, and roll back if mistakes happen.
* Key commands:

  ```bash
  git init                   # start a repo
  git add file.py            # stage file
  git commit -m "message"    # save changes
  git push origin main       # push to GitHub
  git pull origin main       # get updates
  ```
* Benefits: collaboration, version history, branching.

---

✅ In summary, writing **clean, reusable code** is about making your code:

* **Readable** (PEP8, naming, comments, docstrings)
* **Maintainable** (DRY, modular design, logging, version control)
* **Reliable** (unit tests, functions with one purpose)

