

# **Python Sets – Complete Notes**

## **1. Introduction to Sets**

### **Definition**

A **Set** in Python is an **unordered**, **unindexed**, and **mutable** collection of **unique elements**.

It’s used to:

* Remove duplicates
* Perform **mathematical operations** (union, intersection, difference)
* Check membership efficiently (using `in`)

### **Syntax**

```python
my_set = {1, 2, 3, 4}
empty_set = set()   # Correct way to create an empty set
```

> ❌ `{}` creates an **empty dictionary**, not a set.
> ✅ Use `set()` to create an empty set.

---

## **2. Key Properties of Sets**

| Property            | Description                                             |
| ------------------- | ------------------------------------------------------- |
| **Unordered**       | Elements have no fixed position (no indexing).          |
| **Unique Elements** | Duplicates are automatically removed.                   |
| **Mutable**         | You can add or remove elements after creation.          |
| **Heterogeneous**   | Can store different data types (e.g., int, str, float). |
| **Unindexed**       | Elements cannot be accessed using index or slice.       |

### **Example**

```python
s = {1, 2, 3, 2, 4}
print(s)
# Output: {1, 2, 3, 4}  (duplicates removed)
```

---

## **3. Creating Sets**

### **From List / Tuple / String**

```python
set_from_list = set([1, 2, 3, 2])
set_from_tuple = set((10, 20, 30))
set_from_string = set("python")
print(set_from_string)
# Output: {'y', 'o', 't', 'n', 'h', 'p'}  (unordered)
```

---

## **4. Set Operations**

Sets support **mathematical operations** similar to those in set theory.

---

### **A. Union (`|` or `union()`)**

Combines elements from both sets (removes duplicates).

```python
A = {1, 2, 3}
B = {3, 4, 5}

print(A | B)             # Using operator → {1, 2, 3, 4, 5}
print(A.union(B))        # Using method → {1, 2, 3, 4, 5}
```

---

### **B. Intersection (`&` or `intersection()`)**

Returns elements common to both sets.

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A & B)             # Using operator → {3, 4}
print(A.intersection(B)) # Using method → {3, 4}
```

---

### **C. Difference (`-` or `difference()`)**

Returns elements in **A** that are **not in B**.

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A - B)              # Using operator → {1, 2}
print(A.difference(B))    # Using method → {1, 2}
```

---

### **D. Symmetric Difference (`^` or `symmetric_difference()`)**

Returns elements that are in **either set**, but **not in both**.

```python
A = {1, 2, 3}
B = {3, 4, 5}

print(A ^ B)                        # {1, 2, 4, 5}
print(A.symmetric_difference(B))    # {1, 2, 4, 5}
```

---

## **5. Set Methods**

Here are all the **important methods** available for set manipulation:

---

### **A. Adding and Removing Elements**

| Method             | Description                                          | Example           | Output                 |
| ------------------ | ---------------------------------------------------- | ----------------- | ---------------------- |
| `add(x)`           | Adds a single element `x`                            | `s.add(5)`        | `{1, 2, 3, 5}`         |
| `update(iterable)` | Adds multiple elements                               | `s.update([6,7])` | `{1, 2, 3, 6, 7}`      |
| `remove(x)`        | Removes element `x` (raises `KeyError` if not found) | `s.remove(2)`     | `{1,3}`                |
| `discard(x)`       | Removes element `x` (no error if not found)          | `s.discard(2)`    | `{1,3}`                |
| `pop()`            | Removes and returns a random element                 | `s.pop()`         | Random element removed |
| `clear()`          | Removes all elements                                 | `s.clear()`       | `set()`                |

### **Example**

```python
s = {1, 2, 3}
s.add(4)
s.update([5, 6])
s.discard(2)
print(s)
# Output: {1, 3, 4, 5, 6}
```

---

### **B. Set Comparison and Relationships**

| Method              | Description                                       | Example                     | Output |
| ------------------- | ------------------------------------------------- | --------------------------- | ------ |
| `issubset(other)`   | True if all elements of this set are in `other`   | `{1,2}.issubset({1,2,3})`   | `True` |
| `issuperset(other)` | True if this set contains all elements of `other` | `{1,2,3}.issuperset({1,2})` | `True` |
| `isdisjoint(other)` | True if no elements are common                    | `{1,2}.isdisjoint({3,4})`   | `True` |

---

### **C. Copying and Length**

| Method   | Description                       | Example          | Output                |
| -------- | --------------------------------- | ---------------- | --------------------- |
| `copy()` | Returns a shallow copy of the set | `new = s.copy()` | Creates duplicate set |
| `len()`  | Returns number of elements        | `len(s)`         | `5`                   |

---

## **6. Frozen Sets (Immutable Sets)**

A **frozenset** is an **immutable version** of a set — elements cannot be added or removed.

```python
A = frozenset([1, 2, 3, 4])
B = frozenset([3, 4, 5])

print(A | B)   # Union → {1, 2, 3, 4, 5}
# A.add(6)  → ❌ Error: 'frozenset' object has no attribute 'add'
```

Used when you need sets as **dictionary keys** or in **nested structures**.

---

## **7. Examples of Set Operations**

### **Example 1: Unique Values from a List**

```python
nums = [1, 2, 2, 3, 4, 4, 5]
unique = set(nums)
print(unique)
# Output: {1, 2, 3, 4, 5}
```

---

### **Example 2: Common Students in Two Classes**

```python
classA = {"Balaji", "Ravi", "Kumar"}
classB = {"Ravi", "Suresh"}

common = classA & classB
print(common)
# Output: {'Ravi'}
```

---

### **Example 3: Students Only in Class A**

```python
only_A = classA - classB
print(only_A)
# Output: {'Balaji', 'Kumar'}
```

---

### **Example 4: All Students (No Duplicates)**

```python
all_students = classA | classB
print(all_students)
# Output: {'Balaji', 'Ravi', 'Suresh', 'Kumar'}
```

---

## **8. Summary Table**

| Operation / Method             | Description             | Example                   | Output        |        |           |
| ------------------------------ | ----------------------- | ------------------------- | ------------- | ------ | --------- |
| `                              | `/`union()`             | Combines all elements     | `{1,2}        | {2,3}` | `{1,2,3}` |
| `&` / `intersection()`         | Common elements         | `{1,2,3} & {2,3,4}`       | `{2,3}`       |        |           |
| `-` / `difference()`           | In first, not in second | `{1,2,3} - {2,3}`         | `{1}`         |        |           |
| `^` / `symmetric_difference()` | Unique to each set      | `{1,2,3} ^ {2,3,4}`       | `{1,4}`       |        |           |
| `add(x)`                       | Add one item            | `{1,2}.add(3)`            | `{1,2,3}`     |        |           |
| `update()`                     | Add many                | `{1}.update([2,3])`       | `{1,2,3}`     |        |           |
| `remove(x)`                    | Delete item or error    | `s.remove(2)`             | removes 2     |        |           |
| `discard(x)`                   | Delete item safely      | `s.discard(5)`            | no error      |        |           |
| `clear()`                      | Remove all              | `s.clear()`               | `set()`       |        |           |
| `copy()`                       | Duplicate set           | `new = s.copy()`          | same elements |        |           |
| `issubset()`                   | Checks subset           | `{1,2}.issubset({1,2,3})` | `True`        |        |           |
| `issuperset()`                 | Checks superset         | `{1,2,3}.issuperset({2})` | `True`        |        |           |
| `isdisjoint()`                 | Checks no overlap       | `{1,2}.isdisjoint({3})`   | `True`        |        |           |

---

## **9. Key Points to Remember**

* Sets **do not maintain order** — elements may appear randomly.
* Sets **cannot contain mutable types** like lists or dictionaries.
* Useful for **removing duplicates** and **fast membership tests**.
* **Immutable sets** are made using **frozenset()**.
* You **cannot index or slice** sets — use loops or convert to list first.
