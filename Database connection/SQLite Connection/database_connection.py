import sqlite3

con = sqlite3.connect("Practice.db")  # connect with the database
cursor = con.cursor()  # run the query & fetch data from database

# commit -> create , update , delete (not for select)

def create_table():
    query = """
            CREATE TABLE IF NOT EXISTS Users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER
            );
            """
    cursor.execute(query)
    con.commit()


def insert_table(name, age):
    query = """
            INSERT INTO Users(name, age) VALUES (?, ?);
            """
    values = (name, age)
    cursor.execute(query, values)
    con.commit()


def read_table():
    query = "SELECT * FROM Users;"
    cursor.execute(query)
    result = cursor.fetchall()

    for row in result:
        print(row)

def delete_row(id):

    query = """
                delete from Users where id = ?
            """
    value = (id,)
    cursor.execute(query,value)
    con.commit()

# Run functions
create_table()
# insert_table("aadhi shangar", 21)
# insert_table("abhishek", 21)
# insert_table("haridharan", 21)

delete_row(4)

print("Current Users in table:")
read_table()

cursor.close()
con.close()
