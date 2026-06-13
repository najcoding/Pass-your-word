import tkinter as tk
from tkinter import messagebox
def check_strength():
    password = entry_password.get()
    if not password:
        messagebox.showwarning("Input Error", "Please enter a password.")
        return
    length = len(password)
    if length < 6:
        strength = "Weak"
        color = "red"
    elif 6 <= length <= 10:
        strength = "Moderate"
        color = "orange"
    else:
        strength = "Strong"
        color = "green"
    label_result.config(text=f"Password Strength: {strength}", fg=color)
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x200")
root.resizable(False, False)
label_prompt = tk.Label(root, text="Enter Password:", font=("Arial", 12))
label_prompt.pack(pady=10)
entry_password = tk.Entry(root, show="*", width=30, font=("Arial", 12))
entry_password.pack()
btn_check = tk.Button(root, text="Check Strength", command=check_strength, font=("Arial", 12))
btn_check.pack(pady=10)
label_result = tk.Label(root, text="", font=("Arial", 12, "bold"))
label_result.pack(pady=10)
root.mainloop()