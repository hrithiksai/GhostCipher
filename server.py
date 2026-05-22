import socket
import threading

HOST = "127.0.0.1"
PORT = 9999

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server.bind((HOST, PORT))

server.listen()

clients = []
usernames = []


def broadcast(message):

    for client in clients:

        try:
            client.sendall(message)

        except:
            client.close()


def send_user_list():

    users = ",".join(usernames)

    packet = f"USERS:{users}".encode()

    broadcast(packet)


def handle(client):

    while True:

        try:

            data = client.recv(100000)

            if not data:
                break

            # ONLY BROADCAST CHAT MSGS
            if not data.startswith(b"USER:"):

                broadcast(data)

        except:
            break

    if client in clients:

        index = clients.index(client)

        clients.remove(client)

        username = usernames[index]

        usernames.remove(username)

        send_user_list()

    client.close()


def receive():

    while True:

        client, address = server.accept()

        print("Connected:", address)

        # RECEIVE USER PACKET
        user_packet = client.recv(1024)

        username = (
            user_packet.decode()
            .replace("USER:", "")
        )

        usernames.append(username)

        clients.append(client)

        print(username, "joined")

        send_user_list()

        thread = threading.Thread(
            target=handle,
            args=(client,)
        )

        thread.start()


print("Server running...")

receive()