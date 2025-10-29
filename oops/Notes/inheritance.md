
## Inheritance

Inheritance is an **OOPs concept** where a class (child/derived class) can **reuse the properties and methods** of another class (parent/base class).

* Promotes **code reusability**.
* Supports **extensibility** (adding new features without modifying existing code).

---

## 🔹 Types of Inheritance in Python

1. **Single Inheritance**

   * A child class inherits from one parent class.

   ```python
   class Parent:
       def greet(self):
           print("Hello from Parent")

   class Child(Parent):
       pass

   obj = Child()
   obj.greet()
   ```

2. **Multiple Inheritance**

   * A child class inherits from **more than one parent class**.

   ```python
   class A:
       def methodA(self): print("From A")

   class B:
       def methodB(self): print("From B")

   class C(A, B):
       pass

   obj = C()
   obj.methodA()
   obj.methodB()
   ```

3. **Multilevel Inheritance**

   * A class is derived from another derived class (grandparent → parent → child).

   ```python
   class Grandparent:
       def gmethod(self): print("Grandparent")

   class Parent(Grandparent):
       def pmethod(self): print("Parent")

   class Child(Parent):
       def cmethod(self): print("Child")

   obj = Child()
   obj.gmethod()
   ```

4. **Hierarchical Inheritance**

   * Multiple child classes inherit from the **same parent class**.

   ```python
   class Parent:
       def show(self): print("Parent class")

   class Child1(Parent):
       pass

   class Child2(Parent):
       pass

   Child1().show()
   Child2().show()
   ```

5. **Hybrid Inheritance**

   * Combination of multiple inheritance types.
   * Python uses **MRO (Method Resolution Order)** to handle ambiguity.

---

## 🔹 Method Resolution Order (MRO)

* Determines the order in which methods are inherited.
* Follows **C3 Linearization algorithm**.
* Check using:

  ```python
  print(ClassName.__mro__)
  ```

---

## 🔹 Method Overriding in Inheritance

* Child class can **redefine** parent class methods.

```python
class Parent:
    def show(self): print("Parent method")

class Child(Parent):
    def show(self): print("Child method")

obj = Child()
obj.show()   # Child method
```

---

## 🔹 `super()` in Inheritance

* Used to call parent class methods/constructors inside child class.

```python
class Parent:
    def __init__(self):
        print("Parent constructor")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child constructor")

obj = Child()
```

---

✅ **Key Points:**

* Inheritance allows **reusability** and **extensibility**.
* Supports **single, multiple, multilevel, hierarchical, hybrid**.
* Uses **MRO** for resolving conflicts in multiple inheritance.
* Supports **method overriding** and **super()** for parent access.

