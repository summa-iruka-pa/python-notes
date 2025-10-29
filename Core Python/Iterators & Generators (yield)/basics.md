
# 🔹 **Iterators in Python**

An **iterator** is an object that can be iterated (looped) over, one element at a time.
It must implement two methods:

* `__iter__()` → returns the iterator object itself
* `__next__()` → returns the next value, raises `StopIteration` when no more items

### Example: Built-in Iterator

```python
nums = [1, 2, 3]
it = iter(nums)   # get iterator

print(next(it))   # 1
print(next(it))   # 2
print(next(it))   # 3
# print(next(it))  # StopIteration
```

### Custom Iterator

```python
class Counter:
    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current > self.end:
            raise StopIteration
        self.current += 1
        return self.current - 1

for num in Counter(1, 5):
    print(num)
```

✅ Output:

```
1 2 3 4 5
```

---

# 🔹 **Generators in Python**

A **generator** is a simpler way to create iterators using **`yield`** instead of `return`.

* Automatically implements `__iter__()` and `__next__()`.
* Generates values **on the fly** (lazy evaluation → memory efficient).

### Example:

```python
def my_generator():
    yield 1
    yield 2
    yield 3

for val in my_generator():
    print(val)
```

✅ Output:

```
1
2
3
```

---

# 🔹 **How `yield` Works**

* `return` → ends the function completely.
* `yield` → pauses the function, saves its state, and resumes from there on the next call.

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for i in countdown(3):
    print(i)
```

✅ Output:

```
3
2
1
```

---

# 🔹 **Generator Expressions (like list comprehensions)**

```python
squares = (x*x for x in range(5))  # generator expression
print(next(squares))  # 0
print(next(squares))  # 1
print(list(squares))  # [4, 9, 16]
```

---

# 🔹 **Difference: Iterator vs Generator**

| Feature      | Iterator                                | Generator                                   |
| ------------ | --------------------------------------- | ------------------------------------------- |
| Definition   | Object with `__iter__()` & `__next__()` | Function with `yield`                       |
| Memory Usage | Stores all elements in memory           | Lazy evaluation, produces values one by one |
| Complexity   | More code (need class)                  | Less code (just use `yield`)                |
| Example      | `iter([1,2,3])`                         | `(x*x for x in range(5))`                   |

---

# 🔹 **Real-World Example**

Reading a large file using generator:

```python
def read_large_file(filename):
    with open(filename, "r") as f:
        for line in f:
            yield line.strip()

for line in read_large_file("bigdata.txt"):
    print(line)
```

👉 Memory efficient (doesn’t load entire file at once).

---

✨ **Summary**

* **Iterator** → Object that defines `__iter__()` and `__next__()`.
* **Generator** → Simplified iterator using `yield`.
* **`yield`** → pauses function, returns value, resumes later.
* **Generators are memory-efficient** (produce values on demand).

