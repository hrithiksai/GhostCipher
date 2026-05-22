import tkinter as tk
from datetime import datetime


# Save messages to file
def save_message(message):

    with open(
        "chat_history.txt",
        "a"
    ) as file:

        file.write(message + "\n")


# Send message function
def send_message(event=None):

    username = username_box.get()

    message = message_box.get()

    if message != "":

        # Current time
        current_time = datetime.now().strftime(
            "%I:%M %p"
        )

        # Final formatted message
        formatted_message = (
            f"[{current_time}] "
            + username
            + ": "
            + message
        )

        # Show message in chat
        chat_area.insert(
            tk.END,
            formatted_message + "\n"
        )

        # Save message
        save_message(formatted_message)

        # Auto scroll
        chat_area.see(tk.END)

        # Clear input
        message_box.delete(0, tk.END)


# Add user to online users list
def add_user():

    username = username_box.get()

    if username != "":

        existing_users = users_list.get(0, tk.END)

        if username not in existing_users:

            users_list.insert(tk.END, username)


# Remove selected user
def remove_user():

    selected = users_list.curselection()

    if selected:

        users_list.delete(selected)


# Clear chat
def clear_chat():

    chat_area.delete(
        1.0,
        tk.END
    )


# Main window
window = tk.Tk()

window.title("Secure Encrypted Chat")

window.geometry("800x650")

window.configure(bg="#1e1e1e")


# Title label
title_label = tk.Label(
    window,
    text="🔒 Secure Chat Application",
    font=("Arial", 20, "bold"),
    bg="#1e1e1e",
    fg="cyan"
)

title_label.pack(pady=10)


# Username frame
username_frame = tk.Frame(
    window,
    bg="#1e1e1e"
)

username_frame.pack(pady=5)


# Username label
username_label = tk.Label(
    username_frame,
    text="Username:",
    font=("Arial", 12),
    bg="#1e1e1e",
    fg="white"
)

username_label.pack(side=tk.LEFT)


# Username input
username_box = tk.Entry(
    username_frame,
    font=("Arial", 12),
    bg="#2d2d2d",
    fg="white",
    insertbackground="white"
)

username_box.pack(side=tk.LEFT, padx=10)


# Join button
add_user_button = tk.Button(
    username_frame,
    text="Join",
    command=add_user,
    bg="green",
    fg="white"
)

add_user_button.pack(side=tk.LEFT)


# Main content frame
content_frame = tk.Frame(
    window,
    bg="#1e1e1e"
)

content_frame.pack(pady=10)


# Chat area
chat_area = tk.Text(
    content_frame,
    height=25,
    width=60,
    font=("Consolas", 12),
    bg="#2d2d2d",
    fg="white",
    insertbackground="white"
)

chat_area.pack(side=tk.LEFT, padx=10)


# Users frame
users_frame = tk.Frame(
    content_frame,
    bg="#1e1e1e"
)

users_frame.pack(side=tk.LEFT)


# Online users label
users_label = tk.Label(
    users_frame,
    text="🌐 Online Users",
    font=("Arial", 12, "bold"),
    bg="#1e1e1e",
    fg="cyan"
)

users_label.pack()


# Users list
users_list = tk.Listbox(
    users_frame,
    height=20,
    width=20,
    bg="#2d2d2d",
    fg="white",
    font=("Arial", 11)
)

users_list.pack(pady=5)


# Remove user button
remove_user_button = tk.Button(
    users_frame,
    text="Remove User",
    command=remove_user,
    bg="red",
    fg="white"
)

remove_user_button.pack()


# Message frame
message_frame = tk.Frame(
    window,
    bg="#1e1e1e"
)

message_frame.pack(pady=10)


# Message input
message_box = tk.Entry(
    message_frame,
    width=50,
    font=("Arial", 12),
    bg="#2d2d2d",
    fg="white",
    insertbackground="white"
)

message_box.pack(side=tk.LEFT, padx=10)


# ENTER key event
message_box.bind(
    "<Return>",
    send_message
)


# Send button
send_button = tk.Button(
    message_frame,
    text="Send",
    command=send_message,
    font=("Arial", 12, "bold"),
    bg="cyan",
    fg="black",
    width=10
)

send_button.pack(side=tk.LEFT)


# Clear chat button
clear_button = tk.Button(
    message_frame,
    text="Clear",
    command=clear_chat,
    bg="orange",
    fg="black"
)

clear_button.pack(side=tk.LEFT, padx=5)


# Footer
footer = tk.Label(
    window,
    text="AES Encrypted Messaging System",
    font=("Arial", 10),
    bg="#1e1e1e",
    fg="gray"
)

footer.pack(side=tk.BOTTOM, pady=10)


# Run GUI
window.mainloop()