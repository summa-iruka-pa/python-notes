
## `super()`

* `super()` is a built-in function in Python that gives access to **methods of a parent or sibling class** from the current class.
* Most commonly used in **inheritance** to call the **parent class constructor (`__init__`)** or methods.

---

## 🔹 Why do we need `super()`?

* Avoids **explicitly naming the parent class** (helps if hierarchy changes).
* Supports **multiple inheritance** by following Python’s **MRO (Method Resolution Order)**.
* Prevents **duplication of parent calls** in complex inheritance.

---

## 🔹 Syntax

```python
super().method(args)
```

Here:

* `super()` → temporary object of the **superclass** (based on MRO).
* `.method()` → calls the parent’s version of the method.

---

## 🔹 Example 1: Single Inheritance

```python
class Parent:
    def __init__(self):
        print("Parent Constructor")

class Child(Parent):
    def __init__(self):
        super().__init__()   # calls Parent constructor
        print("Child Constructor")

obj = Child()
```

**Output:**

```
Parent Constructor
Child Constructor
```

---

## 🔹 Example 2: Multiple Inheritance (MRO in action)

```python
class A:
    def __init__(self):
        print("A")
        super().__init__()

class B:
    def __init__(self):
        print("B")
        super().__init__()

class C(A, B):
    def __init__(self):
        print("C")
        super().__init__()

obj = C()
```

**MRO order (`C.mro()`):**

```
[C, A, B, object]
```

**Output:**

```
C
A
B
```

👉 Notice how `super()` follows MRO, not just “direct parent”.

---

## 🔹 Internal Working of `super()`

1. Every class in Python has an **MRO (Method Resolution Order)** list.

   * You can see it with:

     ```python
     print(ClassName.mro())
     ```
   * It defines the **search path** for methods.

2. When you call `super().method()`:

   * Python looks at the **current class in MRO**.
   * Finds the **next class in MRO** after the current one.
   * Calls that class’s version of the method.

3. It doesn’t always mean “parent” → it means **next in MRO**.

---

## 🔹 How Python Implements `super()`

Internally:

* `super()` returns a **proxy object** bound to:

  * The **MRO of the current class**.
  * The **instance (`self`)**.
* When `.method()` is called on this proxy:

  * Python walks through MRO starting **after the current class**.
  * Finds the **first matching method**.
  * Executes it.

This is why `super()` works so well in multiple inheritance → it ensures every class is called **once**.

---

## 🔹 Important Points

* Works only inside class methods (because it needs `self`).
* Calls the **next class in MRO**, not just the immediate parent.
* If used in `__init__`, ensures all parent classes initialize properly.

---

✅ **In short**:
`super()` is not “parent class caller”, it’s an **MRO-aware method dispatcher** that ensures proper method resolution in single and multiple inheritance.

---
