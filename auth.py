import bcrypt
from database import connect_db


def register_user():
    db = connect_db()
    cursor = db.cursor()

    username = input("Enter username: ")
    email = input("Enter email: ")
    password = input("Enter password: ")

    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    sql = """
    INSERT INTO users (username, email, password_hash)
    VALUES (%s, %s, %s)
    """

    values = (username, email, password_hash)

    cursor.execute(sql, values)
    db.commit()

    print("User registered successfully!")

    cursor.close()
    db.close()

def login_user():
    db = connect_db()
    cursor = db.cursor()

    username = input("Enter username: ")
    password = input("Enter password: ")

    sql = "SELECT password_hash FROM users WHERE username = %s"

    cursor.execute(sql, (username,))
    user = cursor.fetchone()

    if user:
        stored_hash = user[0]

        if bcrypt.checkpw(
            password.encode("utf-8"),
            stored_hash.encode("utf-8")
        ):
            print("Login successful!")
        else:
            print("Incorrect password.")
    else:
        print("User not found.")

    cursor.close()
    db.close()