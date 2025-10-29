

## 🔹 Categories for Modular Code

### 1. **Models (Data Representation)**

* Stores classes or structures that represent real-world entities.
* Example: `Student`, `Teacher`, `Product`, `Order`.
* **Folder:** `models/`

```python
# models/student.py
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
```

---

### 2. **Utils / Helpers (Reusable Functions)**

* Contains helper functions used across the project.
* Examples: file handling, math calculations, date formatting.
* **File:** `utils.py`

```python
# utils.py
def save_to_file(filename, data):
    with open(filename, "w") as f:
        f.write(str(data))
```

---

### 3. **Services (Business Logic)**

* Handles main operations (rules, workflows).
* Example: in a student system → admission, attendance, grading.
* **Folder:** `services/`

```python
# services/student_service.py
from models.student import Student

students = []

def add_student(name, age):
    students.append(Student(name, age))

def get_students():
    return students
```

---

### 4. **Controllers / Routes (API or User Interface Layer)**

* Connects users (or API requests) with services.
* Example (Flask app):

```python
# app.py
from flask import Flask, jsonify
from services.student_service import add_student, get_students

app = Flask(__name__)

@app.route("/add")
def add():
    add_student("Balaji", 20)
    return "Student added!"

@app.route("/students")
def students_list():
    return jsonify([{"name": s.name, "age": s.age} for s in get_students()])

if __name__ == "__main__":
    app.run()
```

---

### 5. **Tests (Unit & Integration Tests)**

* Contains test cases to validate functionality.
* **Folder:** `tests/`

```python
# tests/test_student.py
import unittest
from models.student import Student

class TestStudent(unittest.TestCase):
    def test_student_creation(self):
        s = Student("Balaji", 20)
        self.assertEqual(s.name, "Balaji")
```

---

### 6. **Config (Settings & Constants)**

* Stores database connections, API keys, environment variables.
* **File:** `config.py`

```python
# config.py
DB_NAME = "school.db"
DEBUG = True
```

---

## 🔹 Example Project Structure

```
project/
├── app.py                # main application (entry point)
├── config.py             # configurations
├── utils.py              # helper functions
├── models/               # data representation
│   ├── student.py
│   └── teacher.py
├── services/             # business logic
│   └── student_service.py
├── tests/                # testing
│   └── test_student.py
```

---

✅ **Summary:**

* **Models** → Data (classes)
* **Utils** → Common helper functions
* **Services** → Business logic (operations)
* **Controllers** → Handle requests / UI
* **Config** → Settings
* **Tests** → Unit tests
