# Important Functions of `conn` (Connection Object)

### 1. `connect()`

Establishes connection to the database.

```python
conn = mysql.connector.connect(host="localhost", user="root", password="1234", database="testdb")
```

### 2. `is_connected()`

Checks if connection is active.

```python
if conn.is_connected():
    print("✅ Connected")
```

### 3. `commit()`

Saves changes (INSERT, UPDATE, DELETE).

```python
conn.commit()
```

### 4. `rollback()`

Undo uncommitted changes.

```python
conn.rollback()
```

### 5. `close()`

Closes the connection.

```python
conn.close()
```

### 6. `cursor()`

Creates a cursor object to execute queries.

```python
cursor = conn.cursor()
```

---

# 🔹 Important Functions of `cursor` (Cursor Object)

### 1. `execute(query, params=None)`

Executes a single SQL query.

```python
cursor.execute("INSERT INTO students (name, age) VALUES (%s, %s)", ("Balaji", 21))
```

### 2. `executemany(query, seq_of_params)`

Executes the same query with multiple sets of values (bulk insert).

```python
query = "INSERT INTO students (name, age) VALUES (%s, %s)"
data = [("Arun", 22), ("Kumar", 23), ("Ravi", 24)]
cursor.executemany(query, data)
conn.commit()
```

### 3. `fetchone()`

Fetches **one row** from the result.

```python
cursor.execute("SELECT * FROM students")
row = cursor.fetchone()
print(row)
```

### 4. `fetchall()`

Fetches **all rows** from the result.

```python
rows = cursor.fetchall()
for r in rows:
    print(r)
```

### 5. `fetchmany(size)`

Fetches a specific number of rows.

```python
rows = cursor.fetchmany(2)  # get 2 rows only
print(rows)
```

### 6. `rowcount`

Gives the number of rows affected by the last query.

```python
cursor.execute("DELETE FROM students WHERE age > 22")
print(cursor.rowcount, "rows deleted")
```

### 7. `lastrowid`

Returns the ID of the last inserted row (useful for AUTO\_INCREMENT fields).

```python
cursor.execute("INSERT INTO students (name, age) VALUES (%s, %s)", ("Suresh", 25))
print("Inserted ID:", cursor.lastrowid)
```

### 8. `close()`

Closes the cursor (frees resources).

```python
cursor.close()
```

---

# ⚡ Bonus: Advanced Features

* **Prepared Statements** → Secure queries using `%s` placeholders.
* **Connection Pooling** → Reuse connections for performance.
* **Transaction Management** → Use `commit()` & `rollback()` together for safety.

---
