import tkinter as tk

# Task 2: Password Strength Checker Logic
def check_strength():
    password = password_entry.get()
    score = 0
    suggestions = []

    # 1. Length Check (At least 12 characters)
    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Make it longer (min 12).")

    # 2. Uppercase Check (Using a Loop)
    has_upper = False
    for char in password:
        if char.isupper():
            has_upper = True
            break
    if has_upper:
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # 3. Digit Check (Using a Loop)
    has_digit = False
    for char in password:
        if char.isdigit():
            has_digit = True
            break
    if has_digit:
        score += 1
    else:
        suggestions.append("Add numbers.")

    # Show results based on the score
    if score <= 1:
        result_label.config(text="Status: WEAK", fg="red")
    elif score == 2:
        result_label.config(text="Status: MODERATE", fg="orange")
    else:
        result_label.config(text="Status: STRONG", fg="green")

# GUI Setup (Tkinter)
window = tk.Tk()
window.title("Sudenaz Yildiz - Security Task")
window.geometry("350x300")

tk.Label(window, text="Password Analyzer", font=("Arial", 12, "bold")).pack(pady=10)
password_entry = tk.Entry(window, show="*", width=25)
password_entry.pack(pady=5)

tk.Button(window, text="Check Strength", command=check_strength).pack(pady=10)
result_label = tk.Label(window, text="Result will show here", font=("Arial", 10))
result_label.pack(pady=10)

window.mainloop()