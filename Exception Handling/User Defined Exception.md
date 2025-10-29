
# 📝 User-Defined Exceptions in Python

## 🔹 What are User-Defined Exceptions?

* Python has many **built-in exceptions** (like `ValueError`, `ZeroDivisionError`, `FileNotFoundError`).
* But sometimes, these **don’t describe the error properly** for your program’s needs.
* In such cases, you can **create your own exceptions**.
* These are called **User-Defined Exceptions** or **Custom Exceptions**.

👉 They help make code more **readable, meaningful, and easier to debug**.

---

## 🔹 How to Create User-Defined Exceptions

* Create a **new class** that **inherits from `Exception`** (or any of its subclasses).
* Raise it using the `raise` keyword.

### ✅ Example 1: Simple Custom Exception

```python
class NegativeNumberError(Exception):
    """Raised when a number is negative"""
    pass

def check_number(num):
    if num < 0:
        raise NegativeNumberError("Negative numbers are not allowed!")
    else:
        print("Valid number:", num)

try:
    check_number(-5)
except NegativeNumberError as e:
    print("Error:", e)
```

Output:

```
Error: Negative numbers are not allowed!
```

---

## 🔹 Adding Custom Messages

You can define your own `__init__` method to include custom error messages.

### ✅ Example 2: Custom Exception with Attributes

```python
class AgeTooLowError(Exception):
    def __init__(self, age, message="Age must be 18 or older"):
        self.age = age
        self.message = message
        super().__init__(self.message)

def check_age(age):
    if age < 18:
        raise AgeTooLowError(age)
    print("Eligible for registration")

try:
    check_age(15)
except AgeTooLowError as e:
    print(f"Error: {e.message} (Given age: {e.age})")
```

Output:

```
Error: Age must be 18 or older (Given age: 15)
```

---

## 🔹 Multiple Custom Exceptions

You can create multiple exception classes for different conditions.

### ✅ Example 3: Banking System

```python
class InsufficientBalanceError(Exception):
    pass

class InvalidAmountError(Exception):
    pass

def withdraw(balance, amount):
    if amount <= 0:
        raise InvalidAmountError("Amount must be positive")
    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance")
    return balance - amount

try:
    balance = 1000
    balance = withdraw(balance, 1500)
except InvalidAmountError as e:
    print("Error:", e)
except InsufficientBalanceError as e:
    print("Error:", e)
```

Output:

```
Error: Insufficient balance
```

---

## 🔹 Best Practices for User-Defined Exceptions

✔ Always inherit from `Exception` (not `BaseException`).
✔ Use meaningful names (`AgeTooLowError`, `InvalidInputError`).
✔ Add helpful messages to explain the problem.
✔ Group related exceptions into a hierarchy if needed.

---

# 🎯 Summary Notes

* **User-Defined Exceptions** = Custom error classes made by developers.
* **Syntax**:

  ```python
  class MyError(Exception):
      pass
  raise MyError("Something went wrong")
  ```
* **Benefits**:

  * More meaningful errors
  * Easier debugging
  * Flexible error handling
* **Features**:

  * Can have custom attributes (`age`, `balance`)
  * Can inherit from `Exception` or subclasses
  * Multiple custom exceptions can be defined
