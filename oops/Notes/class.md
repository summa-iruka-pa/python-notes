
# **Classes in Python**

---

## 🔹 1. What is a Class?

* A **class** is a **blueprint** for creating objects.
* It defines **attributes (variables)** and **methods (functions)** that the objects will have.
* **Objects** are instances of a class.

👉 Example:

```python
class Student:
    def __init__(self, name, age):
        self.name = name   # instance variable
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")

s1 = Student("Balaji", 20)
s1.display()
```

---

## 🔹 2. Components of a Class

1. **Class Name** → Identifier of the class.
2. **Attributes (Variables)**

   * Instance variables (`self.name`)
   * Class variables (`shared by all objects`)
3. **Methods (Functions inside class)**

   * Instance methods
   * Class methods
   * Static methods

---

## 🔹 3. Defining a Class

```python
class ClassName:
    # class variable
    school = "Vel Tech"

    # constructor
    def __init__(self, name, age):
        self.name = name    # instance variable
        self.age = age

    # instance method
    def show(self):
        print(f"{self.name} is {self.age} years old")

    # class method
    @classmethod
    def get_school(cls):
        print("School:", cls.school)

    # static method
    @staticmethod
    def greet():
        print("Hello, welcome!")
```

---

## 🔹 4. `__init__` Method (Constructor)

* Special method to **initialize objects**.
* Called automatically when an object is created.

```python
class Demo:
    def __init__(self, x, y):
        self.x = x
        self.y = y

d = Demo(10, 20)
print(d.x, d.y)
```

---

## 🔹 5. Types of Variables

1. **Instance Variables**

   * Belong to individual objects.
   * Defined using `self`.

   ```python
   self.name = name
   ```

2. **Class Variables**

   * Shared across all objects.
   * Defined directly inside the class.

   ```python
   class Student:
       school = "Vel Tech"   # class variable
   ```

---

## 🔹 6. Types of Methods

1. **Instance Method**

   * First argument is `self`.
   * Works with object data.

   ```python
   def show(self): ...
   ```

2. **Class Method**

   * Defined with `@classmethod`.
   * First argument is `cls` (class reference).

   ```python
   @classmethod
   def method(cls): ...
   ```

3. **Static Method**

   * Defined with `@staticmethod`.
   * No `self` or `cls`.
   * Acts like a normal function but inside a class.

   ```python
   @staticmethod
   def greet(): ...
   ```

---

## 🔹 7. Access Modifiers in Python

* Python doesn’t have true access modifiers like Java, but uses **naming conventions**:

1. **Public** → Default, accessible everywhere.
2. **Protected** → Prefix with `_` (convention, not strict).
3. **Private** → Prefix with `__` (name mangling).

```python
class Demo:
    def __init__(self):
        self.pub = "Public"
        self._prot = "Protected"
        self.__priv = "Private"

d = Demo()
print(d.pub)      # Public
print(d._prot)    # Accessible but discouraged
# print(d.__priv) # ❌ Error
print(d._Demo__priv)  # ✅ Access via name mangling
```

---

## 🔹 8. Special (Dunder) Methods

Python provides **special methods** (start & end with `__`) for operator overloading and customization.

Common ones:

* `__init__` → Constructor
* `__str__` → String representation (`print(obj)`)
* `__len__` → Length (`len(obj)`)
* `__add__` → Overloads `+` operator
* `__eq__` → Overloads `==` operator

👉 Example:

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

p1 = Point(2, 3)
p2 = Point(4, 5)
print(p1 + p2)  # (6, 8)
```

---

## 🔹 9. Inheritance with Classes

* **Single, Multiple, Multilevel, Hierarchical, Hybrid** supported.
* Child class inherits attributes & methods of parent.

```python
class Parent:
    def greet(self):
        print("Hello from Parent")

class Child(Parent):
    def greet(self):
        super().greet()
        print("Hello from Child")

c = Child()
c.greet()
```

---

## 🔹 10. Advantages of Classes

✅ Encapsulation (grouping data + methods)
✅ Reusability (via inheritance)
✅ Readability and structure
✅ Supports polymorphism & abstraction

---

## 🔹 11. Real-Life Examples

1. **Banking System**

   * Base class → `Account`
   * Derived classes → `SavingsAccount`, `CurrentAccount`

2. **University**

   * Base class → `Person`
   * Derived classes → `Student`, `Teacher`

---

# ✅ Summary

* **Class** = Blueprint
* **Object** = Instance of class
* **Variables** → Instance, Class
* **Methods** → Instance, Class, Static
* **Access Control** → Public, Protected, Private
* **Dunder Methods** → Customize object behavior
* **Inheritance** → Reuse + extend functionality

---
