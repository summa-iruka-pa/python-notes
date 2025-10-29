import mysql.connector

con = mysql.connector.connect(
                user = "root" ,
                host= "localhost" ,
                password = "bala0206" ,
                database = "dummy"
                )
cursor = con.cursor()

cursor.execute("""
                create table if not exists Users(
                    id int auto_increment primary key,
                    name text,
                    age int
                    );
                """)
con.commit()

def insert(name,age):

    query = """
                insert into Users(name,age) values(%s,%s); 
            """
    value = (name,age)
    cursor.execute(query,value)
    con.commit()

def select():

    query = """
                select * from Users;
            """
    cursor.execute(query)
    result = cursor.fetchall()

    for row in result:
        print(row)

def delete(id):
    query = """
            delete from Users where id = %s;
            """
    value = (id,)
    cursor.execute(query,value)
    con.commit()


delete(2)
select()
# insert("aadhi shangar",21)
# insert("abhishek",20)
# insert("haridharan",21)