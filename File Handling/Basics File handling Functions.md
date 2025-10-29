
# 📝 File Handling in Python (Complete Notes)

## 🔹 1. What is File Handling?

* File handling allows Python programs to **read from** and **write to** files.
* Useful for saving data permanently (like logs, configs, user data).
* Python provides built-in functions (`open`, `read`, `write`, etc.) to work with files.

---

## 🔹 2. File Opening Modes

The `open(filename, mode)` function is used.

| Mode   | Meaning       | Features                                                           |
| ------ | ------------- | ------------------------------------------------------------------ |
| `"r"`  | Read          | Default mode, opens file for reading (error if file doesn’t exist) |
| `"w"`  | Write         | Creates new file or **overwrites** existing file                   |
| `"a"`  | Append        | Creates file if not exists, writes at the **end**                  |
| `"x"`  | Create        | Creates new file, error if file already exists                     |
| `"b"`  | Binary        | Open in binary mode (e.g., images, PDFs)                           |
| `"t"`  | Text          | Default mode, for text files                                       |
| `"r+"` | Read + Write  | Reads & writes (file must exist)                                   |
| `"w+"` | Write + Read  | Creates/overwrites file, then read/write                           |
| `"a+"` | Append + Read | Creates if not exists, appends, also readable                      |

👉 Modes can be **combined**:

* `"rb"` = read binary
* `"wb"` = write binary
* `"rt"` = read text (default)

---

## 🔹 3. Opening and Closing Files

### Without Context Manager:

```python
f = open("data.txt", "r")
content = f.read()
print(content)
f.close()   # Must be closed manually
```

### With Context Manager (`with`) ✅ Recommended

```python
with open("data.txt", "w") as f:
    f.write("Hello, Python!")  
# File automatically closed after block
```

👉 `with` is better because it **automatically closes** the file even if an error occurs.

---

## 🔹 4. Reading Files

Suppose `data.txt` contains:

```
Hello
Python
World
```

### `read()` → Reads entire file as a string

```python
with open("data.txt", "r") as f:
    data = f.read()
    print(data)
```

Output:

```
Hello
Python
World
```

### `readline()` → Reads one line at a time

```python
with open("data.txt", "r") as f:
    print(f.readline())  # Hello
    print(f.readline())  # Python
```

### `readlines()` → Reads all lines into a list

```python
with open("data.txt", "r") as f:
    lines = f.readlines()
    print(lines)
```

Output:

```
['Hello\n', 'Python\n', 'World']
```

---

## 🔹 5. Writing Files

### `write()` → Write string

```python
with open("data.txt", "w") as f:
    f.write("First Line\n")
    f.write("Second Line\n")
```

👉 Overwrites file if exists.

### `writelines()` → Write multiple lines

```python
lines = ["Line1\n", "Line2\n", "Line3\n"]
with open("data.txt", "w") as f:
    f.writelines(lines)
```

---

## 🔹 6. Appending to Files

```python
with open("data.txt", "a") as f:
    f.write("This will be added at the end.\n")
```

---

## 🔹 7. File Pointer Control

* Every file has a **cursor (pointer)** position.
* Functions:

  * `tell()` → returns current cursor position
  * `seek(offset)` → move cursor to a position

```python
with open("data.txt", "r") as f:
    print(f.read(5))   # Reads first 5 chars
    print(f.tell())    # Position = 5
    f.seek(0)          # Go back to start
    print(f.read())    # Reads full file again
```

---

## 🔹 8. Binary File Handling

For images, audio, PDFs, etc.

### Writing Binary

```python
with open("image.jpg", "rb") as f:
    data = f.read()

with open("copy.jpg", "wb") as f:
    f.write(data)
```

---

## 🔹 9. Exception Handling with Files

```python
try:
    with open("missing.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found!")
```

---

## 🔹 10. Advanced Features

✅ **Iterating line by line** (memory-efficient):

```python
with open("data.txt", "r") as f:
    for line in f:
        print(line.strip())
```

✅ **Check if file exists**:

```python
import os
if os.path.exists("data.txt"):
    print("File exists")
else:
    print("Not found")
```

✅ **Delete a file**:

```python
import os
os.remove("data.txt")
```

---

# 🎯 Summary (Quick Revision)

1. `open(filename, mode)` → open a file
2. Common modes: `r`, `w`, `a`, `x`, `b`, `t`, `r+`, `w+`, `a+`
3. `with` → auto closes files (best practice)
4. Reading: `read()`, `readline()`, `readlines()`
5. Writing: `write()`, `writelines()`
6. Cursor control: `tell()`, `seek()`
7. Binary mode for images/files → `rb`, `wb`
8. Handle errors with `try-except`
9. Use `os` for checking/deleting files

