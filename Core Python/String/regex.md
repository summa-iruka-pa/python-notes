
# 📝 Detailed Explanation of Regex in Python (`re` module)

## 🔹 What is Regex?

Regular Expressions (Regex) are **patterns** used to match text inside strings.
Python provides the `re` module to work with regex.

Think of it like a "search language" for text.

* You can **find** specific words or patterns
* You can **extract** useful information (like emails, phone numbers)
* You can **replace** text
* You can **split** text into parts

---

## 🔹 Common Regex Functions in Python

### 1. `re.search(pattern, string)`

* Searches the string for the **first** location where the pattern matches.
* Returns a **match object** if found, else `None`.

✅ Example:

```python
import re

text = "My phone number is 9876543210"
match = re.search(r"\d{10}", text)  # \d = digit, {10} = exactly 10 digits

if match:
    print("Found:", match.group())   # 9876543210
```

---

### 2. `re.findall(pattern, string)`

* Returns **all non-overlapping matches** of the pattern in a list.

✅ Example:

```python
text = "Contact: 9876543210, 1234567890"
matches = re.findall(r"\d{10}", text)
print(matches)  # ['9876543210', '1234567890']
```

---

### 3. `re.sub(pattern, replace, string)`

* Replaces all matches with the given replacement string.

✅ Example:

```python
text = "Balaji scored 85, Ramesh scored 90"
new_text = re.sub(r"\d+", "XX", text)  # \d+ = one or more digits
print(new_text)  # Balaji scored XX, Ramesh scored XX
```

---

### 4. `re.split(pattern, string)`

* Splits a string into a list **where the pattern occurs**.

✅ Example:

```python
text = "apple,banana;orange|grapes"
fruits = re.split(r"[;|,]", text)  # split on ; or | or ,
print(fruits)  # ['apple', 'banana', 'orange', 'grapes']
```

---

## 🔹 Common Regex Patterns

| Pattern  | Meaning                          | Example                                |       |                          |
| -------- | -------------------------------- | -------------------------------------- | ----- | ------------------------ |
| `.`      | Any character except newline     | `a.c` matches `abc`, `axc`             |       |                          |
| `\d`     | Digit (0–9)                      | `\d{3}` matches `123`                  |       |                          |
| `\D`     | Non-digit                        | Matches letters, symbols               |       |                          |
| `\w`     | Word char (letters, digits, \_)  | `\w+` matches `hello123`               |       |                          |
| `\W`     | Non-word char                    | spaces, symbols                        |       |                          |
| `\s`     | Whitespace (space, tab, newline) | `"a\sb"` matches `"a b"`               |       |                          |
| `\S`     | Non-whitespace                   | `"a\Sb"` matches `"a1b"`               |       |                          |
| `^`      | Start of string                  | `^Hello` matches `Hello world`         |       |                          |
| `$`      | End of string                    | `world$` matches `Hello world`         |       |                          |
| `*`      | 0 or more repetitions            | `ab*` matches `a`, `ab`, `abb`         |       |                          |
| `+`      | 1 or more repetitions            | `ab+` matches `ab`, `abb` but not `a`  |       |                          |
| `?`      | 0 or 1 occurrence                | `colou?r` matches `color`, `colour`    |       |                          |
| `{n}`    | Exactly n repetitions            | `\d{4}` matches `2025`                 |       |                          |
| `{n,}`   | n or more repetitions            | `\d{2,}` matches `12`, `12345`         |       |                          |
| `{n,m}`  | Between n and m repetitions      | `\d{2,4}` matches `12`, `123`, `1234`  |       |                          |
| `[...]`  | Match any one inside brackets    | `[aeiou]` matches vowels               |       |                          |
| `[^...]` | Negation                         | `[^0-9]` matches non-digits            |       |                          |
| \`       | \`                               | OR                                     | \`cat | dog`matches`cat`or`dog\` |
| `()`     | Grouping                         | `(ab)+` matches `ab`, `abab`, `ababab` |       |                          |

---

## 🔹 Example Use Cases

### ✅ Validate Email

```python
email = "test@example.com"
pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
print(bool(re.match(pattern, email)))  # True
```

### ✅ Extract Hashtags

```python
text = "Loving #Python and #AI"
hashtags = re.findall(r"#\w+", text)
print(hashtags)  # ['#Python', '#AI']
```

### ✅ Find Dates

```python
text = "Today is 10-09-2025, tomorrow is 11-09-2025"
dates = re.findall(r"\d{2}-\d{2}-\d{4}", text)
print(dates)  # ['10-09-2025', '11-09-2025']
```

---

# 🎯 Key Points to Remember

* Use `r""` (raw strings) for regex → avoids escape confusion.
* `re.search()` → first match, `re.findall()` → all matches, `re.sub()` → replace, `re.split()` → split.
* Regex is **very powerful**, but can get complex → break patterns step by step.

