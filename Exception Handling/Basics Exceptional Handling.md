
# 📝 Exception Handling in Python (Detailed Notes)

## 🔹 What is an Exception?

* An **exception** is an error that happens during program execution.
* If not handled, Python will stop the program and show an error.
* Example:

```python
x = 10 / 0   # ZeroDivisionError
y = int("abc")  # ValueError
```

👉 To prevent the program from crashing, we use **exception handling**.

---

## 🔹 1. `try` and `except`

The **basic structure** of exception handling.

```python
try:
    x = 10 / 0
except ZeroDivisionError:
    print("You cannot divide by zero!")
```

✔ **How it works**:

* Code inside `try` runs first.
* If an exception occurs, Python jumps to the matching `except`.
* If no exception occurs, `except` block is skipped.

---

## 🔹 2. Handling Multiple Exceptions

We can handle different error types separately.

```python
try:
    num = int("abc")
except ValueError:
    print("Value Error occurred")
except TypeError:
    print("Type Error occurred")
```

👉 If you don’t care about the type of error, you can catch multiple together:

```python
try:
    num = int("abc")
except (ValueError, TypeError) as e:
    print("Error:", e)
```

---

## 🔹 3. `finally` Block

* The `finally` block **always runs**, whether an exception occurs or not.
* Useful for cleanup (closing files, releasing resources).

```python
try:
    f = open("test.txt", "r")
    print(f.read())
except FileNotFoundError:
    print("File not found!")
finally:
    print("Closing file (if open)")
    f.close()
```

---

## 🔹 4. `else` Block

* Runs **only if no exception** occurs.
* Helps to separate success code from exception code.

```python
try:
    x = 10 / 2
except ZeroDivisionError:
    print("Division by zero error!")
else:
    print("Division successful:", x)
```

Output:

```
Division successful: 5.0
```

---

## 🔹 5. Raising Exceptions (`raise`)

* You can **manually throw errors** using `raise`.

```python
def check_age(age):
    if age < 18:
        raise ValueError("Age must be 18 or older")
    else:
        print("Valid age")

check_age(15)   # Raises ValueError
```

---

## 🔹 6. Custom Exceptions

You can create your own exception classes.

```python
class NegativeNumberError(Exception):
    pass

def check_number(num):
    if num < 0:
        raise NegativeNumberError("Negative numbers not allowed")
    else:
        print("Valid number:", num)

check_number(-5)
```

---

# 🎯 Summary of Exception Handling Functions

| Keyword           | Purpose                                |
| ----------------- | -------------------------------------- |
| `try`             | Code block to test for errors          |
| `except`          | Handles error if occurs                |
| `else`            | Runs only if no exception              |
| `finally`         | Runs always (cleanup tasks)            |
| `raise`           | Manually throw an exception            |
| `Exception` class | Base for all errors, can be customized |

---

✅ **Example using all together**:

```python
try:
    num = int(input("Enter a number: "))
    result = 10 / num
except ValueError:
    print("Invalid input! Please enter a number.")
except ZeroDivisionError:
    print("Cannot divide by zero!")
else:
    print("Division successful:", result)
finally:
    print("Program finished.")
```
