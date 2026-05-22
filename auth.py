import sqlite3
import hashlib
from tkinter import filedialog
import tkinter as tk


# Hash password
def hash_password(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# Register user
def register():

    username = input("Enter username: ")

    password = input("Enter password: ")


    # Select profile picture
    root = tk.Tk()

    root.withdraw()

    profile_pic = filedialog.askopenfilename(
        title="Select Profile Picture"
    )


    hashed_password = hash_password(password)


    conn = sqlite3.connect("users.db")

    cursor = conn.cursor()


    cursor.execute(
        "INSERT INTO users VALUES (?, ?, ?)",
        (
            username,
            hashed_password,
            profile_pic
        )
    )

    conn.commit()

    conn.close()

    print("User registered successfully")


# Login user
def login():

    username = input("Enter username: ")

    password = input("Enter password: ")


    hashed_password = hash_password(password)


    conn = sqlite3.connect("users.db")

    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT username, profile_pic
        FROM users
        WHERE username=? AND password=?
        """,
        (
            username,
            hashed_password
        )
    )

    result = cursor.fetchone()

    conn.close()


    if result:

        print("Login successful")

        return result

    else:

        print("Invalid username or password")

        return None


# Menu
print("1. Register")
print("2. Login")

choice = input("Choose: ")


if choice == "1":

    register()


elif choice == "2":

    user = login()

    if user:

        username = user[0]

        profile_pic = user[1]

        print("Welcome", username)

        print("Profile:", profile_pic)