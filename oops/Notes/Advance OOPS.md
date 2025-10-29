
# Advanced OOP Concepts in Python – Complete Notes

---

## 1️⃣ Class vs Static Methods

### 📌 Instance Method

* Default method type in classes.
* Requires `self` (instance reference).
* Can access/modify **instance attributes** and **class attributes**.

```python
class Student:
    def __init__(self, name):
        self.name = name

    def greet(self):  # instance method
        return f"Hello, I am {self.name}"
```

---

### 📌 Class Method

* Declared with `@classmethod`.
* Takes `cls` as the first parameter (reference to the class).
* Used for **class-level operations** (not tied to a single object).

```python
class Student:
    school = "ABC"  # class attribute

    @classmethod
    def get_school(cls):
        return cls.school

print(Student.get_school())  # ABC
```

---

### 📌 Static Method

* Declared with `@staticmethod`.
* Takes **no `self` or `cls`**.
* Used for **utility/helper functions** that don’t depend on instance or class state.

```python
class Student:
    @staticmethod
    def greet():
        return "Hello!"
```

---

### 🔑 Quick Comparison

| Method Type     | First Arg | Can access instance (`self`) | Can access class (`cls`) | Use Case                   |
| --------------- | --------- | ---------------------------- | ------------------------ | -------------------------- |
| Instance Method | `self`    | ✅ Yes                        | ✅ Yes                    | Work with object data      |
| Class Method    | `cls`     | ❌ No                         | ✅ Yes                    | Work with class-level data |
| Static Method   | None      | ❌ No                         | ❌ No                     | Utility functions          |

---

## 2️⃣ Multiple Constructors

* Python does **not** support method overloading directly (only one `__init__`).
* We can simulate multiple constructors using `@classmethod`.

```python
class Person:
    def __init__(self, name, age):
        self.name, self.age = name, age

    # alternative constructor
    @classmethod
    def from_birth_year(cls, name, year):
        return cls(name, 2025 - year)

p1 = Person("Alice", 22)
p2 = Person.from_birth_year("Bob", 2000)
```

📌 Benefit → Provides **flexibility** in object creation.

---

## 3️⃣ Method Resolution Order (MRO)

* Defines **the order in which Python looks for methods** in inheritance.
* Follows **C3 Linearization** (Depth-first + left-to-right order).
* Can be checked using `.__mro__` or `mro()`.

```python
class A: pass
class B(A): pass
class C(A): pass
class D(B, C): pass

print(D.__mro__)
```

📌 Output (order of method lookup):

```
(<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>)
```

---

## 4️⃣ Mixins

* A **mixin** is a small, reusable class providing **additional functionality**.
* Not intended to be used alone → always combined with other classes.
* Helps avoid **code duplication**.

```python
class JsonMixin:
    def to_json(self):
        return self.__dict__

class Person(JsonMixin):
    def __init__(self, name, age):
        self.name, self.age = name, age

p = Person("Alice", 30)
print(p.to_json())  # {'name': 'Alice', 'age': 30}
```

📌 Key Rule:

* Keep mixins **focused** on one behavior.
* Do **not** use mixins as full base classes.

---

## 5️⃣ Dataclasses

* Introduced in Python **3.7+** (`dataclasses` module).
* Automatically adds methods like `__init__`, `__repr__`, `__eq__`.
* Best for classes that mainly **store data**.

```python
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

p1 = Point(10, 20)
print(p1)  # Point(x=10, y=20)
```

📌 Benefits:

* Less boilerplate.
* Type annotations improve readability.
* Supports default values, immutability (`frozen=True`), comparisons, etc.

---

## 6️⃣ Metaclasses

* **Classes that create classes**.
* Every class in Python is an instance of a **metaclass** (default = `type`).
* Allows customizing **class creation**.

### 📌 Example

```python
class Meta(type):
    def __new__(cls, name, bases, dct):
        dct['category'] = 'CustomClass'
        return super().__new__(cls, name, bases, dct)

class MyClass(metaclass=Meta):
    pass

print(MyClass.category)  # CustomClass
```

📌 Key Uses:

* Enforcing rules (e.g., making sure classes have certain methods).
* Auto-modifying class attributes.
* Frameworks (like Django ORM) use metaclasses heavily.

---

# 📌 Summary Table

| Concept                     | Purpose                                        | Example                         |
| --------------------------- | ---------------------------------------------- | ------------------------------- |
| **Class vs Static Methods** | Control over instance, class, or utility scope | `@classmethod`, `@staticmethod` |
| **Multiple Constructors**   | Alternative ways to initialize objects         | `from_birth_year()`             |
| **MRO**                     | Defines method lookup order in inheritance     | `.__mro__`                      |
| **Mixins**                  | Add reusable functionality to classes          | `JsonMixin`                     |
| **Dataclasses**             | Auto-generate methods for data storage         | `@dataclass`                    |
| **Metaclasses**             | Control how classes are created                | `class X(metaclass=Meta)`       |

