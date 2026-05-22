import customtkinter as ctk
from PIL import Image
import tkinter as tk
from datetime import datetime
import socket
import threading
from cryptography.fernet import Fernet


# =========================================
# APP SETTINGS
# =========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


# =========================================
# NETWORK SETTINGS
# =========================================

HOST = "127.0.0.1"
PORT = 9999


# =========================================
# AES KEY
# =========================================

key = b'JOLjAOyHSpCpubrgkeYSW0-PHadgsdJWTC3t2olaUw4='

cipher = Fernet(key)


# =========================================
# SAVE CHAT HISTORY
# =========================================

def save_message(message):

    with open(
        "chat_history.txt",
        "a",
        encoding="utf-8"
    ) as file:

        file.write(message + "\n")


# =========================================
# MAIN CHAT FUNCTION
# =========================================

def start_chat(username, profile_pic):

    # =====================================
    # SOCKET CONNECTION
    # =====================================

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    client.connect((HOST, PORT))

    # SEND USERNAME TO SERVER
    client.send(
        f"USER:{username}".encode()
    )


    # =====================================
    # SEND MESSAGE
    # =====================================

    def send_message(event=None):

        message = message_entry.get()

        if message.strip() != "":

            current_time = datetime.now().strftime(
                "%H:%M"
            )

            formatted_message = (
                f"[{current_time}] "
                f"{username}: {message}"
            )

            # ENCRYPT MESSAGE
            encrypted_message = cipher.encrypt(
                formatted_message.encode()
            )

            # SEND TO SERVER
            client.send(encrypted_message)

            # SAVE HISTORY
            save_message(formatted_message)

            # CLEAR ENTRY
            message_entry.delete(0, "end")


    # =====================================
    # RECEIVE MESSAGES
    # =====================================

    def receive_messages():

        while True:

            try:

                data = client.recv(100000)

                if not data:
                    break

                # =================================
                # USERS LIST
                # =================================

                if data.startswith(b"USERS:"):

                    users = (
                        data.decode()[6:]
                        .split(",")
                    )

                    users_list.delete(
                        0,
                        "end"
                    )

                    for user in users:

                        users_list.insert(
                            "end",
                            "🟢 " + user
                        )

                else:

                    # =================================
                    # ENCRYPTED MESSAGE
                    # =================================

                    decrypted_message = (
                        cipher.decrypt(data)
                        .decode()
                    )

                    chat_box.insert(
                        "end",
                        decrypted_message + "\n"
                    )

                    chat_box.see("end")

            except Exception as e:

                print(
                    "Connection Error:",
                    e
                )

                client.close()

                break


    # =====================================
    # CLEAR CHAT
    # =====================================

    def clear_chat():

        chat_box.delete(
            "1.0",
            "end"
        )


    # =====================================
    # MAIN WINDOW
    # =====================================

    window = ctk.CTk()

    window.title("GhostCipher Messenger")

    # FULL SCREEN
    window.state("zoomed")


    # =====================================
    # BACKGROUND IMAGE
    # =====================================

    bg_image = ctk.CTkImage(
        Image.open("assets/bg.png"),
        size=(1920, 1080)
    )

    bg_label = ctk.CTkLabel(
        window,
        image=bg_image,
        text=""
    )

    bg_label.place(
        x=0,
        y=0,
        relwidth=1,
        relheight=1
    )


    # =====================================
    # SIDEBAR
    # =====================================

    sidebar = ctk.CTkFrame(
        window,
        width=320,
        corner_radius=20,
        fg_color="#111111"
    )

    sidebar.pack(
        side="left",
        fill="y",
        padx=15,
        pady=15
    )


    # =====================================
    # TITLE
    # =====================================

    title = ctk.CTkLabel(
        sidebar,
        text="👻 GHOSTCIPHER",
        font=("Consolas", 28, "bold"),
        text_color="#00ff99"
    )

    title.pack(pady=20)


    # =====================================
    # PROFILE FRAME
    # =====================================

    profile_frame = ctk.CTkFrame(
        sidebar,
        fg_color="#1a1a1a",
        corner_radius=20
    )

    profile_frame.pack(
        padx=15,
        pady=10,
        fill="x"
    )


    # =====================================
    # PROFILE IMAGE
    # =====================================

    profile_image = ctk.CTkImage(
        Image.open(profile_pic),
        size=(90, 90)
    )

    profile_label = ctk.CTkLabel(
        profile_frame,
        image=profile_image,
        text=""
    )

    profile_label.pack(pady=10)


    # =====================================
    # USERNAME
    # =====================================

    profile_name = ctk.CTkLabel(
        profile_frame,
        text=username,
        font=("Consolas", 20, "bold"),
        text_color="#00ff99"
    )

    profile_name.pack()


    # =====================================
    # STATUS
    # =====================================

    profile_status = ctk.CTkLabel(
        profile_frame,
        text="🟢 SECURE CONNECTION ACTIVE",
        font=("Consolas", 11),
        text_color="gray"
    )

    profile_status.pack(pady=5)


    # =====================================
    # ONLINE USERS TITLE
    # =====================================

    online_title = ctk.CTkLabel(
        sidebar,
        text="🌐 ONLINE AGENTS",
        font=("Consolas", 18, "bold"),
        text_color="#00ff99"
    )

    online_title.pack(pady=20)


    # =====================================
    # USERS LIST
    # =====================================

    users_list = tk.Listbox(
        sidebar,
        bg="#0d0f14",
        fg="#00ff99",
        font=("Consolas", 12),
        width=25,
        height=15,
        bd=0,
        highlightthickness=0
    )

    users_list.pack(pady=10)


    # =====================================
    # MAIN FRAME
    # =====================================

    main_frame = ctk.CTkFrame(
        window,
        corner_radius=20,
        fg_color="#111111"
    )

    main_frame.pack(
        side="right",
        fill="both",
        expand=True,
        padx=15,
        pady=15
    )


    # =====================================
    # CHAT HEADER
    # =====================================

    chat_header = ctk.CTkLabel(
        main_frame,
        text="🔐 END-TO-END ENCRYPTED CHANNEL",
        font=("Consolas", 24, "bold"),
        text_color="#00ff99"
    )

    chat_header.pack(pady=20)


    # =====================================
    # CHAT BOX
    # =====================================

    chat_box = tk.Text(
        main_frame,
        bg="#0d0f14",
        fg="#00ff99",
        font=("Consolas", 13),
        insertbackground="#00ff99",
        bd=0
    )

    chat_box.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )


    # =====================================
    # SYSTEM MESSAGE
    # =====================================

    chat_box.insert(
        "end",
        "[SYSTEM] 🔑 Secure encrypted tunnel established...\n\n"
    )


    # =====================================
    # MESSAGE FRAME
    # =====================================

    message_frame = ctk.CTkFrame(
        main_frame,
        fg_color="transparent"
    )

    message_frame.pack(
        pady=15
    )


    # =====================================
    # MESSAGE ENTRY
    # =====================================

    message_entry = ctk.CTkEntry(
        message_frame,
        placeholder_text="Enter Secure Message...",
        width=850,
        height=55,
        corner_radius=20,
        font=("Arial", 15)
    )

    message_entry.pack(
        side="left",
        padx=10
    )

    message_entry.bind(
        "<Return>",
        send_message
    )


    # =====================================
    # SEND BUTTON
    # =====================================

    send_button = ctk.CTkButton(
        message_frame,
        text="SEND",
        fg_color="#00aa66",
        hover_color="#00ff99",
        text_color="black",
        width=130,
        height=55,
        corner_radius=20,
        font=("Arial", 15, "bold"),
        command=send_message
    )

    send_button.pack(side="left")


    # =====================================
    # CLEAR BUTTON
    # =====================================

    clear_button = ctk.CTkButton(
        message_frame,
        text="CLEAR",
        fg_color="#ff8800",
        hover_color="#ffaa00",
        text_color="black",
        width=130,
        height=55,
        corner_radius=20,
        font=("Arial", 15, "bold"),
        command=clear_chat
    )

    clear_button.pack(
        side="left",
        padx=10
    )


    # =====================================
    # RECEIVE THREAD
    # =====================================

    receive_thread = threading.Thread(
        target=receive_messages
    )

    receive_thread.daemon = True

    receive_thread.start()


    # =====================================
    # RUN WINDOW
    # =====================================

    window.mainloop()