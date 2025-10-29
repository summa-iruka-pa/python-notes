

# **Arrays in Python (`array` module)**

## **1. Introduction**

An **array** is a **collection of elements of the same data type**, stored in contiguous memory locations.
Python provides **lists**, but they can store **mixed types** (e.g., int, float, string).
To store elements of **only one type efficiently**, we use the **`array` module**.

### **When to Use Arrays**

* When you need to store **large numeric data** efficiently.
* When all elements are of the **same type**.
* When **memory efficiency** is important (compared to lists).

---

## **2. Importing and Creating Arrays**

### **Syntax**

```python
from array import array

array(typecode, [initializer])
```

### **Parameters**

* **typecode** → specifies the data type of elements
* **initializer** → a list or iterable with initial values (optional)

### **Example**

```python
from array import array

numbers = array('i', [10, 20, 30, 40])
print(numbers)
# Output: array('i', [10, 20, 30, 40])
```

---

## **3. Typecodes in Arrays**

| Typecode | C Type        | Python Type | Size (bytes) | Example                  |
| -------- | ------------- | ----------- | ------------ | ------------------------ |
| `'b'`    | signed char   | int         | 1            | `array('b', [1, -2, 3])` |
| `'B'`    | unsigned char | int         | 1            | `array('B', [1, 2, 3])`  |
| `'i'`    | signed int    | int         | 2 or 4       | `array('i', [10, 20])`   |
| `'I'`    | unsigned int  | int         | 2 or 4       | `array('I', [10, 20])`   |
| `'l'`    | signed long   | int         | 4            | `array('l', [10, 20])`   |
| `'L'`    | unsigned long | int         | 4            | `array('L', [10, 20])`   |
| `'f'`    | float         | float       | 4            | `array('f', [1.2, 3.4])` |
| `'d'`    | double        | float       | 8            | `array('d', [1.2, 3.4])` |

---

## **4. Accessing Array Elements**

Arrays are **indexed** and **ordered**, just like lists.

```python
from array import array
arr = array('i', [10, 20, 30, 40, 50])

print(arr[0])   # 10
print(arr[-1])  # 50
```

---

## **5. Traversing an Array**

### **Using a Loop**

```python
for x in arr:
    print(x, end=" ")
# Output: 10 20 30 40 50
```

### **Using Index**

```python
for i in range(len(arr)):
    print(arr[i])
```

---

## **6. Adding Elements**

| Method             | Description                 | Example                | Result                         |
| ------------------ | --------------------------- | ---------------------- | ------------------------------ |
| `append(x)`        | Adds one element at the end | `arr.append(60)`       | `[10, 20, 30, 40, 50, 60]`     |
| `extend(iterable)` | Adds multiple elements      | `arr.extend([70, 80])` | `[10, 20, 30, 40, 50, 70, 80]` |
| `insert(index, x)` | Inserts element at position | `arr.insert(2, 25)`    | `[10, 20, 25, 30, 40, 50]`     |

### **Example**

```python
arr = array('i', [10, 20, 30])
arr.append(40)
arr.extend([50, 60])
arr.insert(1, 15)
print(arr)
# Output: array('i', [10, 15, 20, 30, 40, 50, 60])
```

---

## **7. Removing Elements**

| Method         | Description                                          | Example          | Result       |
| -------------- | ---------------------------------------------------- | ---------------- | ------------ |
| `pop([index])` | Removes and returns element at index (default: last) | `arr.pop()`      | removes last |
| `remove(x)`    | Removes first occurrence of element `x`              | `arr.remove(20)` | removes 20   |
| `clear()`      | Removes all elements                                 | `arr.clear()`    | `array('i')` |

### **Example**

```python
arr = array('i', [10, 20, 30, 40])
arr.pop(2)       # removes 30
arr.remove(10)   # removes 10
print(arr)
# Output: array('i', [20, 40])
```

---

## **8. Searching and Counting**

| Method     | Description                          | Example         | Output |
| ---------- | ------------------------------------ | --------------- | ------ |
| `index(x)` | Returns the first index of value `x` | `arr.index(20)` | `0`    |
| `count(x)` | Returns how many times `x` appears   | `arr.count(10)` | `1`    |

### **Example**

```python
arr = array('i', [10, 20, 30, 10])
print(arr.index(20))  # 1
print(arr.count(10))  # 2
```

---

## **9. Updating Elements**

Since arrays are mutable, we can change their elements directly using indexing.

```python
arr = array('i', [10, 20, 30, 40])
arr[1] = 99
print(arr)
# Output: array('i', [10, 99, 30, 40])
```

---

## **10. Reversing and Buffer Operations**

| Method          | Description                            | Example             | Output              |
| --------------- | -------------------------------------- | ------------------- | ------------------- |
| `reverse()`     | Reverses the array in place            | `arr.reverse()`     | reversed            |
| `buffer_info()` | Returns memory address & element count | `arr.buffer_info()` | `(address, length)` |
| `typecode`      | Returns typecode of array              | `arr.typecode`      | `'i'`               |

### **Example**

```python
arr = array('i', [1, 2, 3, 4, 5])
arr.reverse()
print(arr)             # array('i', [5, 4, 3, 2, 1])
print(arr.buffer_info())  # (memory_address, 5)
print(arr.typecode)       # 'i'
```

---

## **11. Converting Arrays**

### **Array to List**

```python
arr = array('i', [1, 2, 3, 4])
lst = arr.tolist()
print(lst)  # [1, 2, 3, 4]
```

### **List to Array**

```python
lst = [10, 20, 30]
arr = array('i', lst)
print(arr)  # array('i', [10, 20, 30])
```

---

## **12. Array Slicing**

Just like lists, arrays support slicing.

```python
arr = array('i', [10, 20, 30, 40, 50])
print(arr[1:4])   # array('i', [20, 30, 40])
print(arr[::-1])  # array('i', [50, 40, 30, 20, 10])
```

---

## **13. Copying Arrays**

You can copy arrays using:

```python
arr1 = array('i', [1, 2, 3])
arr2 = arr1[:]
print(arr2)
# Output: array('i', [1, 2, 3])
```

---

## **14. Comparing Arrays**

Arrays of the same type and elements are equal.

```python
a1 = array('i', [1, 2, 3])
a2 = array('i', [1, 2, 3])
print(a1 == a2)  # True
```

---

## **15. Example Program**

### **Program: Basic Array Operations**

```python
from array import array

# Create an integer array
arr = array('i', [10, 20, 30, 40])

# Add elements
arr.append(50)
arr.insert(2, 25)
print("After adding:", arr)

# Remove elements
arr.remove(20)
print("After removing 20:", arr)

# Traverse
print("Elements:")
for num in arr:
    print(num, end=' ')

# Reverse and convert to list
arr.reverse()
print("\nReversed:", arr)
print("As list:", arr.tolist())
```

**Output:**

```
After adding: array('i', [10, 20, 25, 30, 40, 50])
After removing 20: array('i', [10, 25, 30, 40, 50])
Elements:
10 25 30 40 50 
Reversed: array('i', [50, 40, 30, 25, 10])
As list: [50, 40, 30, 25, 10]
```

---

## **16. Summary Table**

| Operation    | Method                      | Example               | Description             |
| ------------ | --------------------------- | --------------------- | ----------------------- |
| Create array | `array(typecode, iterable)` | `array('i', [1,2,3])` | Create array            |
| Append       | `append(x)`                 | `arr.append(10)`      | Add one element         |
| Extend       | `extend(list)`              | `arr.extend([1,2])`   | Add multiple elements   |
| Insert       | `insert(index, x)`          | `arr.insert(2, 99)`   | Insert element          |
| Pop          | `pop(index)`                | `arr.pop()`           | Remove last or by index |
| Remove       | `remove(x)`                 | `arr.remove(20)`      | Remove value            |
| Reverse      | `reverse()`                 | `arr.reverse()`       | Reverse array           |
| Index        | `index(x)`                  | `arr.index(30)`       | Get index of value      |
| Count        | `count(x)`                  | `arr.count(5)`        | Count occurrences       |
| To list      | `tolist()`                  | `arr.tolist()`        | Convert to list         |
| Buffer       | `buffer_info()`             | `arr.buffer_info()`   | Memory info             |

---

## **17. Key Differences: List vs Array**

| Feature          | List                 | Array (from `array` module)     |
| ---------------- | -------------------- | ------------------------------- |
| Type restriction | Can hold mixed types | Must hold same data type        |
| Memory usage     | Higher               | Lower                           |
| Speed            | Slower               | Faster for numeric data         |
| Type enforcement | No                   | Yes (via typecode)              |
| Module required  | No                   | Yes (`from array import array`) |

---

## **18. Important Notes**

* Arrays are **best suited for numeric data**.
* They are **faster and more memory-efficient** than lists for homogeneous data.
* Use **NumPy arrays** for **advanced numerical computation**.
* You **cannot directly mix data types** inside an array.
