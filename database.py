import mysql.connector

def connect_db():
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Vika@66577",
        database="user_authentication"
    )

    return db