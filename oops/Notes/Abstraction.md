
#  Abstraction in Python

---

## 📌 Definition

**Abstraction** = **Hiding implementation details** and showing **only the essential features**.

* Focuses on **what an object does**, not **how it does it**.
* Helps in building **cleaner, more modular, and maintainable code**.
* Achieved in Python using the **`abc` (Abstract Base Class) module**.

---

## 🔹 Key Points

1. Abstract classes cannot be instantiated (you **cannot create objects** of them).
2. Abstract classes define **abstract methods** → methods declared but not implemented.
3. Subclasses must implement all abstract methods, otherwise they are also abstract.
4. Provides a **template** for child classes.

---

## 🛠️ Abstract Classes in Python

Defined using:

* `ABC` → Abstract Base Class (imported from `abc`).
* `@abstractmethod` → Decorator to declare an abstract method.

### ✅ Example

```python
from abc import ABC, abstractmethod

# Abstract Class
class Vehicle(ABC):
    @abstractmethod
    def move(self):   # abstract method
        pass

# Concrete Classes
class Car(Vehicle):
    def move(self):
        print("🚗 Car drives on roads")

class Boat(Vehicle):
    def move(self):
        print("⛵ Boat sails on water")

# Usage
v = Car()
v.move()   # 🚗 Car drives on roads
```

📌 **Note**:
If `Car` didn’t implement `move()`, it would remain abstract and instantiation would cause an error.

---

## 🔹 Partial Abstraction

Abstract classes can also have **normal (concrete) methods** along with abstract ones.

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self): pass

    def breathe(self):   # concrete method
        print("Breathing...")

class Dog(Animal):
    def sound(self):
        print("Woof Woof")

d = Dog()
d.sound()     # Woof Woof
d.breathe()   # Breathing...
```

📌 Benefit: You can provide **common functionality** in the abstract class while forcing subclasses to implement specific methods.

---

## 🔹 Interfaces in Python

Python doesn’t have a direct **interface** keyword like Java or C#.
Instead, interfaces are created using **abstract classes with only abstract methods**.

### ✅ Example

```python
from abc import ABC, abstractmethod

# Interface Example
class PaymentGateway(ABC):
    @abstractmethod
    def pay(self, amount): pass

class PayPal(PaymentGateway):
    def pay(self, amount):
        print(f"Paid {amount} using PayPal")

class Stripe(PaymentGateway):
    def pay(self, amount):
        print(f"Paid {amount} using Stripe")

# Works like an interface
p1 = PayPal()
p1.pay(100)

p2 = Stripe()
p2.pay(250)
```

📌 **Key Point**:
Interfaces enforce that all classes provide **the same set of methods**, ensuring **consistency**.

---

## 🔹 Real-World Example

Think of **Bank Transactions**:

* Every bank must provide `deposit()` and `withdraw()`.
* But each bank may implement it differently.

```python
from abc import ABC, abstractmethod

class Bank(ABC):
    @abstractmethod
    def deposit(self, amount): pass

    @abstractmethod
    def withdraw(self, amount): pass

class SBI(Bank):
    def deposit(self, amount): print(f"SBI Deposit {amount}")
    def withdraw(self, amount): print(f"SBI Withdraw {amount}")

class HDFC(Bank):
    def deposit(self, amount): print(f"HDFC Deposit {amount}")
    def withdraw(self, amount): print(f"HDFC Withdraw {amount}")

bank = SBI()
bank.deposit(500)
bank.withdraw(200)
```

---

# 📊 Comparison

| Concept            | Meaning                                | Implementation in Python                    |
| ------------------ | -------------------------------------- | ------------------------------------------- |
| **Abstraction**    | Hiding details, showing essentials     | `abc.ABC` + `@abstractmethod`               |
| **Abstract Class** | Class with abstract + concrete methods | Inheriting from `ABC`                       |
| **Interface**      | Blueprint with only abstract methods   | Abstract class with only `@abstractmethod`s |

---

# 📌 Summary Notes

* **Abstraction** = Focus on *what* not *how*.
* Achieved using **abstract classes** (`ABC`, `@abstractmethod`).
* Abstract classes → cannot be instantiated, may contain abstract + concrete methods.
* Interfaces → abstract classes with only abstract methods.
* Helps in **code organization, reusability, and enforce rules** across subclasses.
