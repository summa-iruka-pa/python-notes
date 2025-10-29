
# 🔄 Polymorphism in Python

### 📌 Definition

Polymorphism = **“many forms”**.
In OOP, it means the same method or operation behaves **differently** depending on the object or context.

* Helps in **code reusability**.
* Improves **flexibility** of programs.
* Allows writing **generalized functions** that can work with different types of objects.

---

## 1️⃣ Method Overriding (Runtime Polymorphism)

* Happens when a **child class redefines a method** from its parent class.
* The method in the child **replaces** the parent’s version.
* Useful when the child needs **specialized behavior**.

### ✅ Example

```python
class Bird:
    def sound(self):
        print("Chirp Chirp")

class Duck(Bird):
    def sound(self):   # overriding
        print("Quack Quack")

class Crow(Bird):
    def sound(self):   # overriding
        print("Caw Caw")

# Same method, different behavior
for bird in [Duck(), Crow()]:
    bird.sound()
```

**Output**:

```
Quack Quack
Caw Caw
```

📌 **Key Point**: Which method runs is decided **at runtime**, based on the object type.

---

## 2️⃣ Method Overloading (Compile-Time Polymorphism)

* In many languages (like Java, C++), **multiple methods** with the same name but different parameters are allowed.
* **Python doesn’t support true method overloading**.
* Instead, we achieve it using:

  * **Default arguments**
  * **`*args` / `**kwargs`**

### ✅ Example (using `*args`)

```python
class Calculator:
    def add(self, *args):   # accepts any number of arguments
        return sum(args)

calc = Calculator()
print(calc.add(5, 10))         # 15
print(calc.add(1, 2, 3, 4, 5)) # 15
```

📌 **Key Point**:

* Python keeps **only the latest definition** of a method.
* Workaround = flexible parameters.

---

## 3️⃣ Duck Typing

* Python follows the principle:
  👉 **“If it walks like a duck and quacks like a duck, it’s a duck.”**
* Object type doesn’t matter, as long as it has the **required behavior** (method/attribute).
* Focuses on **behavior, not inheritance**.

### ✅ Example

```python
class Duck:
    def sound(self):
        print("Quack Quack")

class Dog:
    def sound(self):
        print("Woof Woof")

def make_sound(animal):
    animal.sound()   # doesn’t care about type

make_sound(Duck())   # Quack Quack
make_sound(Dog())    # Woof Woof
```

📌 **Key Point**:

* `make_sound()` works for any object with a `.sound()` method, regardless of its class.
* This makes code more **flexible and extensible**.

---

# 📊 Comparison

| Concept                | Meaning                                              | Example                                 |
| ---------------------- | ---------------------------------------------------- | --------------------------------------- |
| **Method Overriding**  | Child class redefines parent’s method                | `Duck.sound()` overrides `Bird.sound()` |
| **Method Overloading** | Multiple methods with same name but different params | Simulated in Python using `*args`       |
| **Duck Typing**        | Type doesn’t matter, only behavior matters           | Any object with `.sound()` works        |

---

# 📌 Summary Notes

* **Polymorphism** = One interface, many implementations.
* **Overriding** → Achieved naturally in Python (runtime polymorphism).
* **Overloading** → Not directly supported, simulated with `*args` / default params.
* **Duck Typing** → Pythonic way to achieve polymorphism by focusing on behavior instead of type.
