
# Tutorial: MySQL Connectivity with Python (`mysql-connector`)

---

## 1. 🔹 Install `mysql-connector-python`

Before connecting Python with MySQL, install the required package:

```bash
pip install mysql-connector-python
```

---

## 2. 🔹 Import the Library

In your Python file:

```python
import mysql.connector
```

---

## 3. 🔹 Establish a Connection

```python
conn = mysql.connector.connect(
    host="localhost",      # MySQL server host
    user="root",           # MySQL username
    password="yourpassword",  # MySQL password
    database="testdb"      # Database name (must exist already)
)

if conn.is_connected():
    print("✅ Connected to MySQL successfully!")
```

---

## 4. 🔹 Create a Cursor Object

The **cursor** lets you execute SQL queries:

```python
cursor = conn.cursor()
```

---

## 5. 🔹 Create a Table

```python
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT
)
""")
print("✅ Table created successfully!")
```

---

## 6. 🔹 Insert Data

```python
query = "INSERT INTO students (name, age) VALUES (%s, %s)"
values = ("Balaji", 21)
cursor.execute(query, values)

conn.commit()  # Save changes
print("✅ Record inserted successfully!")
```

---

## 7. 🔹 Fetch Data

```python
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

for row in rows:
    print(row)
```

---

## 8. 🔹 Update Data

```python
query = "UPDATE students SET age = %s WHERE name = %s"
values = (22, "Balaji")
cursor.execute(query, values)

conn.commit()
print("✅ Record updated successfully!")
```

---

## 9. 🔹 Delete Data

```python
query = "DELETE FROM students WHERE name = %s"
values = ("Balaji",)
cursor.execute(query, values)

conn.commit()
print("✅ Record deleted successfully!")
```

---

## 10. 🔹 Close Connection

Always close the cursor and connection after work:

```python
cursor.close()
conn.close()
print("✅ Connection closed!")
```

---

# 📌 Complete Example

```python
import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="yourpassword",
    database="testdb"
)

if conn.is_connected():
    print("✅ Connected to MySQL successfully!")

cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT
)
""")

# Insert record
query = "INSERT INTO students (name, age) VALUES (%s, %s)"
values = ("Balaji", 21)
cursor.execute(query, values)
conn.commit()

# Fetch data
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Close
cursor.close()
conn.close()
```

---

# ⚡ Extra Tips

✅ Use **`try-except`** for error handling with `mysql.connector.Error`.
✅ Use **`fetchone()`** if you want just one row.
✅ Use **connection pooling** for large projects.
✅ Use **parameterized queries** (`%s`) to avoid SQL injection.

---
