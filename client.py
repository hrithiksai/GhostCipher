import socket
import threading
import hashlib
import sqlite3
from cryptography.fernet import Fernet
def hash_password(password):

    return hashlib.sha256(password.encode()).hexdigest()
# SAME key for all clients
key = b'JOLjAOyHSpCpubrgkeYSW0-PHadgsdJWTC3t2olaUw4='

cipher = Fernet(key)
def login():

    username = input("Enter username: ")

    password = input("Enter password: ")

    hashed_password = hash_password(password)


    conn = sqlite3.connect("users.db")

    cursor = conn.cursor()


    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, hashed_password)
    )

    result = cursor.fetchone()

    conn.close()


    if result:

        print("Login successful")

        return username

    else:

        print("Invalid username or password")

        return None

username = login()

if username is None:

    exit()

HOST = '127.0.0.1'
PORT = 9999


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))


# Receive messages
def receive():

    while True:

        try:

            message = client.recv(1024)

            # Decrypt message
            decrypted_message = cipher.decrypt(message)

            print(decrypted_message.decode())

        except Exception as e:

            print("Error!",e)

            client.close()

            break


# Send messages
def write():

    while True:

        message = f"{username}: {input('')}"

        # Encrypt message
        encrypted_message = cipher.encrypt(message.encode())

        client.send(encrypted_message)


receive_thread = threading.Thread(target=receive)

receive_thread.start()


write_thread = threading.Thread(target=write)

write_thread.start()