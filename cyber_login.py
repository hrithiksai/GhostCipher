import customtkinter as ctk
from tkinter import filedialog
from PIL import Image
import sqlite3
import hashlib

from secure_chat_gui import start_chat


# ========================================
# SETTINGS
# ========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


# ========================================
# DATABASE
# ========================================

conn = sqlite3.connect("users.db")

cursor = conn.cursor()


# ========================================
# HASH PASSWORD
# ========================================

def hash_password(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# ========================================
# PROFILE SELECT
# ========================================

selected_profile = ""


def choose_profile():

    global selected_profile

    filepath = filedialog.askopenfilename(
        title="Select Profile Picture"
    )

    if filepath:

        selected_profile = filepath

        profile_status.configure(
            text="✅ Profile Selected",
            text_color="#00ffcc"
        )


# ========================================
# REGISTER USER
# ========================================

def register_user():

    username = register_username.get()

    password = register_password.get()

    if (
        username == ""
        or password == ""
        or selected_profile == ""
    ):

        register_status.configure(
            text="Fill all fields",
            text_color="#ff5555"
        )

        return


    hashed_password = hash_password(
        password
    )


    cursor.execute(
        "INSERT INTO users VALUES (?, ?, ?)",
        (
            username,
            hashed_password,
            selected_profile
        )
    )

    conn.commit()


    register_status.configure(
        text="✅ Registration Successful",
        text_color="#00ffcc"
    )


# ========================================
# LOGIN USER
# ========================================

def login_user():

    username = login_username.get()

    password = login_password.get()


    hashed_password = hash_password(
        password
    )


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


    if result:

        login_window.destroy()

        start_chat(
            result[0],
            result[1]
        )

    else:

        login_status.configure(
            text="❌ Invalid Credentials",
            text_color="#ff5555"
        )


# ========================================
# MAIN WINDOW
# ========================================

login_window = ctk.CTk()

login_window.title(
    "CyberSecure Authentication"
)

login_window.geometry("1400x800")

login_window.resizable(False, False)


# ========================================
# BACKGROUND IMAGE
# ========================================

bg_image = ctk.CTkImage(
    Image.open("assets/bg.png"),
    size=(1400, 800)
)

bg_label = ctk.CTkLabel(
    login_window,
    image=bg_image,
    text=""
)

bg_label.place(
    relwidth=1,
    relheight=1
)


# ========================================
# CENTER FRAME
# ========================================

center_frame = ctk.CTkFrame(
    login_window,
    width=1180,
    height=620,
    corner_radius=35,
    fg_color="#0b1622",
    border_width=2,
    border_color="#00e5ff"
)

center_frame.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
)


# ========================================
# LEFT LOGIN FRAME
# ========================================

left_frame = ctk.CTkFrame(
    center_frame,
    width=500,
    height=540,
    corner_radius=30,
    fg_color="#132235",
    border_width=2,
    border_color="#00e5ff"
)

left_frame.place(
    x=45,
    y=40
)


# ========================================
# RIGHT REGISTER FRAME
# ========================================

right_frame = ctk.CTkFrame(
    center_frame,
    width=500,
    height=540,
    corner_radius=30,
    fg_color="#1b1f3a",
    border_width=2,
    border_color="#d000ff"
)

right_frame.place(
    x=635,
    y=40
)


# ========================================
# LEFT PANEL CONTENT
# ========================================

title = ctk.CTkLabel(
    left_frame,
    text="🔒 CYBERSECURE",
    font=("Consolas", 34, "bold"),
    text_color="#00ffff"
)

title.place(
    relx=0.5,
    y=60,
    anchor="center"
)


subtitle = ctk.CTkLabel(
    left_frame,
    text="Encrypted Access Terminal",
    font=("Consolas", 15),
    text_color="#d0d0d0"
)

subtitle.place(
    relx=0.5,
    y=110,
    anchor="center"
)


login_title = ctk.CTkLabel(
    left_frame,
    text="LOGIN",
    font=("Consolas", 30, "bold"),
    text_color="#00ffcc"
)

login_title.place(
    relx=0.5,
    y=185,
    anchor="center"
)


# ========================================
# LOGIN ENTRIES
# ========================================

login_username = ctk.CTkEntry(
    left_frame,
    placeholder_text="Username",
    width=340,
    height=52,
    corner_radius=18,
    fg_color="#223344",
    border_color="#00e5ff",
    text_color="#ffffff",
    font=("Arial", 15)
)

login_username.place(
    relx=0.5,
    y=260,
    anchor="center"
)


login_password = ctk.CTkEntry(
    left_frame,
    placeholder_text="Password",
    show="*",
    width=340,
    height=52,
    corner_radius=18,
    fg_color="#223344",
    border_color="#00e5ff",
    text_color="#ffffff",
    font=("Arial", 15)
)

login_password.place(
    relx=0.5,
    y=340,
    anchor="center"
)


# ========================================
# LOGIN BUTTON
# ========================================

login_button = ctk.CTkButton(
    left_frame,
    text="ACCESS SYSTEM",
    width=340,
    height=55,
    corner_radius=20,
    fg_color="#00d9ff",
    hover_color="#00ffff",
    text_color="black",
    font=("Arial", 15, "bold"),
    command=login_user
)

login_button.place(
    relx=0.5,
    y=430,
    anchor="center"
)


login_status = ctk.CTkLabel(
    left_frame,
    text="",
    font=("Consolas", 12),
    text_color="#ff5555"
)

login_status.place(
    relx=0.5,
    y=495,
    anchor="center"
)


# ========================================
# RIGHT PANEL CONTENT
# ========================================

register_title = ctk.CTkLabel(
    right_frame,
    text="REGISTER",
    font=("Consolas", 30, "bold"),
    text_color="#ff66ff"
)

register_title.place(
    relx=0.5,
    y=70,
    anchor="center"
)


# ========================================
# REGISTER ENTRIES
# ========================================

register_username = ctk.CTkEntry(
    right_frame,
    placeholder_text="New Username",
    width=340,
    height=52,
    corner_radius=18,
    fg_color="#2a2f48",
    border_color="#d000ff",
    text_color="#ffffff",
    font=("Arial", 15)
)

register_username.place(
    relx=0.5,
    y=170,
    anchor="center"
)


register_password = ctk.CTkEntry(
    right_frame,
    placeholder_text="New Password",
    show="*",
    width=340,
    height=52,
    corner_radius=18,
    fg_color="#2a2f48",
    border_color="#d000ff",
    text_color="#ffffff",
    font=("Arial", 15)
)

register_password.place(
    relx=0.5,
    y=250,
    anchor="center"
)


# ========================================
# PROFILE BUTTON
# ========================================

profile_button = ctk.CTkButton(
    right_frame,
    text="UPLOAD PROFILE",
    width=340,
    height=52,
    corner_radius=18,
    fg_color="#6840b8",
    hover_color="#8a5cff",
    text_color="white",
    font=("Arial", 14, "bold"),
    command=choose_profile
)

profile_button.place(
    relx=0.5,
    y=335,
    anchor="center"
)


profile_status = ctk.CTkLabel(
    right_frame,
    text="No Profile Selected",
    text_color="#dddddd",
    font=("Consolas", 12)
)

profile_status.place(
    relx=0.5,
    y=395,
    anchor="center"
)


# ========================================
# REGISTER BUTTON
# ========================================

register_button = ctk.CTkButton(
    right_frame,
    text="CREATE ACCOUNT",
    width=340,
    height=55,
    corner_radius=20,
    fg_color="#c000ff",
    hover_color="#ea00ff",
    text_color="white",
    font=("Arial", 15, "bold"),
    command=register_user
)

register_button.place(
    relx=0.5,
    y=470,
    anchor="center"
)


register_status = ctk.CTkLabel(
    right_frame,
    text="",
    font=("Consolas", 12),
    text_color="#00ffcc"
)

register_status.place(
    relx=0.5,
    y=530,
    anchor="center"
)


# ========================================
# FOOTER
# ========================================

footer = ctk.CTkLabel(
    login_window,
    text="AES-256 SECURE AUTHENTICATION ACTIVE",
    font=("Consolas", 12),
    text_color="#00ffff"
)

footer.place(
    relx=0.5,
    rely=0.965,
    anchor="center"
)


# ========================================
# RUN APP
# ========================================

login_window.mainloop()