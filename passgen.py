import random
import string
import tkinter as tk
from tkinter import messagebox

# Function to generate password
def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showerror("Error", "Enter a positive number")
            return

        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")

# Create main window
window = tk.Tk()
window.title("Password Generator")
window.geometry("400x200")
window.resizable(False, False)

# Labels
tk.Label(window, text="Password Generator", font=("Arial", 16)).pack(pady=10)
tk.Label(window, text="Enter Password Length:").pack()

# Entry for length
length_entry = tk.Entry(window)
length_entry.pack(pady=5)

# Generate button
tk.Button(window, text="Generate Password", command=generate_password).pack(pady=10)

# Entry to display password
password_entry = tk.Entry(window, width=35)
password_entry.pack()

# Run the application
window.mainloop()
