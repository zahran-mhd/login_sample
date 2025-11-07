import tkinter as tk
from tkinter import messagebox

# Function to handle login
def login():
    username = username_entry.get()
    password = password_entry.get()

    # Simple validation
    if username == "admin" and password == "1234":
        messagebox.showinfo("Login Successful", f"Welcome, {username}!")
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

# Create main window
root = tk.Tk()
root.title("Login Page")
root.geometry("300x200")
root.resizable(False, False)

# Title label
tk.Label(root, text="Login", font=("Arial", 16, "bold")).pack(pady=10)

# Username field
tk.Label(root, text="Username:").pack()
username_entry = tk.Entry(root)
username_entry.pack()

# Password field
tk.Label(root, text="Password:").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

# Login button
tk.Button(root, text="Login", command=login, bg="blue", fg="white", width=10).pack(pady=10)

# Run main loop
root.mainloop()
