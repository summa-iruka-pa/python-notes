
# 🔐 Encapsulation in Python

### 📌 Definition

Encapsulation is an **OOP principle** where data (attributes) and methods (functions) that operate on that data are bundled together inside a class.
It helps with:

* **Data protection** → Prevents accidental modification.
* **Controlled access** → Allows safe interaction with private data.
* **Code organization** → Keeps related logic in one place.

---

## 🔹 Access Modifiers in Python

Unlike some languages (Java, C++), Python doesn’t have strict keywords (`private`, `protected`). Instead, it uses **naming conventions**:

1. **Public (default)**

   * Accessible everywhere (inside and outside the class).

   ```python
   class Student:
       def __init__(self, name):
           self.name = name  # public

   s = Student("Balaji")
   print(s.name)  # ✅ Accessible
   ```

2. **Protected (`_var`)**

   * Indicated by a single underscore.
   * By convention: *should not* be accessed directly outside the class, but technically possible.

   ```python
   class Student:
       def __init__(self, name):
           self._name = name  # protected (convention)

   s = Student("Balaji")
   print(s._name)  # ⚠️ Accessible, but not recommended
   ```

3. **Private (`__var`)**

   * Indicated by double underscores.
   * Python applies **name mangling** (`_ClassName__var`) to make it harder to access directly.

   ```python
   class Student:
       def __init__(self, roll):
           self.__roll = roll  # private

   s = Student(101)
   # print(s.__roll)  ❌ Error
   print(s._Student__roll)  # ✅ Name-mangled access
   ```

---

# ⚙️ Getter & Setter Methods

Since private variables cannot (or should not) be accessed directly, we use **methods to get and set values safely**.

### ✅ Example

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance   # private

    # Getter method
    def get_balance(self):
        return self.__balance

    # Setter method
    def set_balance(self, amount):
        if amount >= 0:     # validation
            self.__balance = amount
        else:
            print("❌ Balance cannot be negative")

acc = BankAccount(500)
print(acc.get_balance())   # 500
acc.set_balance(1000)      # ✅ updates
print(acc.get_balance())   # 1000
```

### 📌 Why use Getter & Setter?

* Protects data with **validation rules**.
* Maintains **consistency** in attributes.
* Allows changing internal implementation without breaking outside code.

---

# 🏷️ `@property` Decorator

Python provides a cleaner way to handle **getters and setters** using the `@property` decorator.
It allows you to **access methods like attributes**.

---

### ✅ Example with `@property`

```python
class Person:
    def __init__(self, age):
        self._age = age  # protected (internal use)

    # Getter
    @property
    def age(self):
        return self._age

    # Setter
    @age.setter
    def age(self, value):
        if value >= 0:
            self._age = value
        else:
            print("❌ Age cannot be negative")

p = Person(20)
print(p.age)    # ✅ Access like attribute (calls getter)
p.age = 25      # ✅ Calls setter
print(p.age)    # 25
```

---

### ⚖️ Comparison: Getter/Setter vs `@property`

| Feature                | Getter/Setter (traditional)                            | `@property`                  |
| ---------------------- | ------------------------------------------------------ | ---------------------------- |
| Syntax                 | Explicit `get_x()` / `set_x()`                         | Access like normal attribute |
| Readability            | Verbose                                                | Clean, Pythonic              |
| Backward compatibility | Useful when migrating from public to private variables | Best for new code            |
| Control                | Provides validation                                    | Provides validation          |

---

# 📌 Summary Notes

* **Encapsulation**: Bundling attributes + methods, controlling access.
* **Public** → Accessible everywhere.
* **Protected (`_var`)** → Conventionally internal use.
* **Private (`__var`)** → Name-mangled, restricted access.
* **Getter/Setter** → Control access, add validation.
* **`@property`** → Pythonic way to define getters/setters, allowing attribute-like access.

