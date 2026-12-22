import tkinter as tk
from tkinter import messagebox
import sqlite3
from database import get_connection

def signup(email, password):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO users (email, password) VALUES (?,?)",
                    (email, password))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Signup successful")
    except:
        messagebox.showerror("Error", "User already exists")

def login(email, password, root):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE email=? AND password=?",
                (email, password))
    user = cur.fetchone()
    conn.close()

    if user:
        root.destroy()
        import main
        main.open_dashboard()
    else:
        messagebox.showerror("Error", "Invalid credentials")

def login_screen():
    root = tk.Tk()
    root.title("Login")
    root.geometry("300x250")

    tk.Label(root, text="Email").pack()
    email_entry = tk.Entry(root)
    email_entry.pack()

    tk.Label(root, text="Password").pack()
    pass_entry = tk.Entry(root, show="*")
    pass_entry.pack()

    tk.Button(
        root,
        text="Login",
        command=lambda: login(email_entry.get(), pass_entry.get(), root)
    ).pack(pady=5)

    tk.Button(
        root,
        text="Sign Up",
        command=lambda: signup(email_entry.get(), pass_entry.get())
    ).pack()

    root.mainloop()

