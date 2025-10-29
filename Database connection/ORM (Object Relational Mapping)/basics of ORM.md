
# ORM (Object Relational Mapping)

---

## 🔹 1. What is ORM?

- **ORM = Object Relational Mapping**  
- It is a technique that allows developers to **interact with a database using object-oriented programming (OOP) concepts** instead of raw SQL queries.  
- ORM maps **Python classes** → **Database tables** and **objects** → **rows**.  

👉 Example:  
- Class `User` → Table `users`  
- Object `User(name="Balaji")` → Row in `users` table  

---

## 🔹 2. Why ORM?

Without ORM (using SQL directly):  
```python
cursor.execute("INSERT INTO users (name, age) VALUES ('Balaji', 21)")
```

With ORM:  
```python
user = User(name="Balaji", age=21)
session.add(user)
session.commit()
```

✅ Cleaner  
✅ Safer (avoids SQL injection)  
✅ Easier to maintain  

---

## 🔹 3. Popular ORM Libraries in Python

1. **SQLAlchemy ORM** – Most widely used (works with MySQL, PostgreSQL, SQLite, Oracle, etc.)  
2. **Django ORM** – Comes built-in with Django framework  
3. **Peewee ORM** – Lightweight alternative  
4. **Pony ORM** – Uses Python expressions instead of SQL  

---

## 🔹 4. Core Concepts in ORM

### 4.1 Mapping
- A Python class maps to a database table.  
- Class attributes map to table columns.  

```python
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    age = Column(Integer)
```

---

### 4.2 Engine
- Connects ORM with the actual database (MySQL, SQLite, etc.).  

```python
from sqlalchemy import create_engine
engine = create_engine("sqlite:///mydb.db")   # SQLite
```

---

### 4.3 Session
- Acts like a **workspace** to interact with the database.  
- Keeps track of objects before committing them to DB.  

```python
from sqlalchemy.orm import sessionmaker
Session = sessionmaker(bind=engine)
session = Session()
```

---

### 4.4 CRUD Operations with ORM

- **Create (Insert):**
  ```python
  new_user = User(name="Balaji", age=21)
  session.add(new_user)
  session.commit()
  ```

- **Read (Select):**
  ```python
  users = session.query(User).all()
  for u in users:
      print(u.id, u.name, u.age)
  ```

- **Update:**
  ```python
  user = session.query(User).filter_by(name="Balaji").first()
  user.age = 22
  session.commit()
  ```

- **Delete:**
  ```python
  session.delete(user)
  session.commit()
  ```

---

### 4.5 Relationships in ORM

ORM also handles relationships between tables:

- **One-to-Many**  
- **Many-to-Many**  

Example (One-to-Many: A Department has many Employees):  

```python
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    employees = relationship("Employee", back_populates="department")

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    dept_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="employees")
```

---

## 🔹 5. Advantages of ORM

✅ **No SQL needed** – easier for Python developers  
✅ **Readable & Maintainable code** – OOP style  
✅ **Database Independent** – switch from SQLite → MySQL → PostgreSQL easily  
✅ **Security** – prevents SQL Injection  
✅ **Relationships** – easy handling of foreign keys & joins  

---

## 🔹 6. Disadvantages of ORM

❌ Can be **slower** than raw SQL for very complex queries  
❌ Abstracts SQL → less control over optimization  
❌ Learning curve (ORM syntax vs SQL syntax)  

---

## 🔹 7. ORM in Frameworks

- **Django ORM:**  
  Example:  
  ```python
  class User(models.Model):
      name = models.CharField(max_length=50)
      age = models.IntegerField()
  ```

- **SQLAlchemy ORM:** (used in Flask apps)  
  ```python
  class User(Base):
      __tablename__ = "users"
      id = Column(Integer, primary_key=True)
      name = Column(String(50))
      age = Column(Integer)
  ```

---

## 🔹 8. When to Use ORM vs Raw SQL?

- Use **ORM**:
  - For web apps (Flask/Django)  
  - When maintainability is more important  
  - For small to medium projects  

- Use **Raw SQL**:
  - For **complex queries** requiring optimization  
  - When performance is critical  
  - For heavy analytics  

---

# ✅ Summary (Interview Points)

- ORM = Maps Python classes ↔ Database tables.  
- Helps perform CRUD without SQL queries.  
- SQLAlchemy ORM is widely used in Flask projects.  
- Django ORM comes built-in with Django.  
- Advantages: clean code, security, portability.  
- Disadvantages: slower, less control.  
