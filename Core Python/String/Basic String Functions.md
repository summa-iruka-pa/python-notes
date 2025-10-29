
## 🔹 1. **Single Quotes (`' '`)**

* You can define a string using **single quotes**.
* Example:

```python
str1 = 'Hello'
print(str1)   # Output: Hello
```

* If the string itself contains a double quote, single quotes are useful:

```python
str2 = 'He said, "Python is fun!"'
print(str2)
```

---

## 🔹 2. **Double Quotes (`" "`)**

* Strings can also be defined using **double quotes**.
* Example:

```python
str3 = "Python is awesome"
print(str3)   # Output: Python is awesome
```

* Useful if the string contains **apostrophes (`'`)**:

```python
str4 = "It's a sunny day"
print(str4)
```

---

## 🔹 3. **Triple Quotes (`''' '''` or `""" """`)**

* **Triple quotes** are used for:

  * Multi-line strings
  * Docstrings (documentation for functions/classes)
* Example:

```python
str5 = '''This is
a multi-line
string in Python'''
print(str5)
```

* You can also use `""" """`:

```python
str6 = """Python allows both
single and double triple quotes"""
print(str6)
```

---

## 🔹 4. **Escape Sequences (`\`)**

Escape sequences let you insert special characters inside strings.

| Escape Sequence | Meaning                     | Example                              |
| --------------- | --------------------------- | ------------------------------------ |
| `\'`            | Single quote                | `'It\'s fine' → It's fine`           |
| `\"`            | Double quote                | `"He said \"Yes\""` → He said "Yes"  |
| `\\`            | Backslash                   | `"C:\\Users\\Balaji"`                |
| `\n`            | New line                    | `"Hello\nWorld"` → prints on 2 lines |
| `\t`            | Tab space                   | `"Hello\tWorld"`                     |
| `\r`            | Carriage return             | `"Hello\rWorld"` → Worldo            |
| `\b`            | Backspace                   | `"Hello\bWorld"` → HellWorld         |
| `\f`            | Form feed (new page effect) | `"Hello\fWorld"`                     |
| `\ooo`          | Octal value                 | `"\110\145\154"` → Hel               |
| `\xhh`          | Hexadecimal value           | `"\x48\x65\x6C"` → Hel               |

Example:

```python
text = "Hello\nPython\tWorld\""
print(text)
```

**Output:**

```
Hello
Python	World"
```

---

✅ **Summary:**

* `' '` and `" "` → single-line strings
* `''' '''` or `""" """` → multi-line strings / docstrings
* Escape sequences (`\n`, `\t`, `\\`, etc.) → special formatting inside strings
