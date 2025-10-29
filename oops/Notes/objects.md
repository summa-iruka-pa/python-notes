Alright Balaji 👍 You’ve learned **class** already, now let’s go into **complete notes on Object in Python**. I’ll explain everything step by step, with diagrams in mind so it’s clear and exam-ready.


# **Object in Python**

---

## 🔹 1. What is an Object?

* An **object** is an **instance of a class**.
* A class is the **blueprint**, and an object is the **real entity** created from that blueprint.
* Objects allow us to represent **real-world entities** in programming.

👉 Example:

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Balaji", 20)   # s1 → object
s2 = Student("Arun", 22)     # s2 → another object
```

Here:

* `s1` and `s2` are **objects**.
* They store **individual data** but share the same class structure.

---

## 🔹 2. Characteristics of an Object

Every object has:

1. **Identity** → A unique address in memory (`id(obj)`).
2. **State** → The data/attributes it holds (`obj.__dict__`).
3. **Behavior** → The methods it can perform.

👉 Example:

```python
print(id(s1))        # Identity
print(s1.__dict__)   # State → {'name': 'Balaji', 'age': 20}
s1.name = "Bala"     # Behavior → updating state
```

---

## 🔹 3. Creating Objects

Syntax:

```python
object_name = ClassName(arguments)
```

* When creating an object:

  1. **`__new__`** → Allocates memory.
  2. **`__init__`** → Initializes attributes.
  3. Returns the object reference.

---

## 🔹 4. How Objects Store Data

* Each object has its own **namespace dictionary** (`__dict__`) to store attributes.
* Example:

```python
print(s1.__dict__)  # {'name': 'Balaji', 'age': 20}
print(s2.__dict__)  # {'name': 'Arun', 'age': 22}
```

So objects **do not overwrite each other’s data**.

---

## 🔹 5. Accessing Object Data

* Using **dot notation**:

```python
print(s1.name)    # Balaji
print(s2.age)     # 22
```

* You can add attributes at runtime:

```python
s1.course = "AI"
print(s1.course)
```

---

## 🔹 6. Multiple Objects

* A class can create **many objects**.
* Each object is independent.

```python
s3 = Student("Karthik", 21)
print(s3.__dict__)
```

---

## 🔹 7. Object Methods

Objects can call methods defined in the class.

```python
class Student:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, I am {self.name}")

s = Student("Balaji")
s.greet()   # Hello, I am Balaji
```

Internally:

```python
Student.greet(s)
```

→ The object (`s`) is passed as `self`.

---

## 🔹 8. Class vs Object

| **Class**                   | **Object**                      |
| --------------------------- | ------------------------------- |
| Blueprint or template       | Instance created from the class |
| Defines variables & methods | Stores real values              |
| Exists once in memory       | Can be many                     |
| Type of object              | Actual entity                   |

---

## 🔹 9. Built-in Functions with Objects

* `id(obj)` → Unique identity of object.
* `type(obj)` → Class of object.
* `isinstance(obj, Class)` → Checks if object belongs to a class.

```python
print(id(s1))
print(type(s1))         # <class '__main__.Student'>
print(isinstance(s1, Student))  # True
```

---

## 🔹 10. Deleting Objects

Objects are destroyed by Python’s **Garbage Collector** when no reference exists.

```python
del s1
```

After deletion, `s1` is no longer accessible.

---

## 🔹 11. Special Methods for Objects

Objects can use **dunder methods** to behave like built-in types:

* `__str__` → String representation
* `__eq__` → Compare objects
* `__add__` → Add two objects

👉 Example:

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __str__(self):
        return f"({self.x}, {self.y})"

p = Point(3, 4)
print(p)   # (3, 4)
```

---

# ✅ **Summary**

* **Object** = Instance of a class (real-world entity).
* Has **identity, state, and behavior**.
* Stored in memory with a unique `id`.
* Attributes stored in `__dict__`.
* Methods automatically bind to objects (`self`).
* Objects can be created, modified, and destroyed dynamically.
* Multiple objects can exist from the same class.

