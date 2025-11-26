import tkinter as tk
from tkinter import ttk
import random

# Character sets
UPPERCASE = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LOWERCASE = "abcdefghijklmnopqrstuvwxyz"
DIGITS = "0123456789"
SYMBOLS = "!@#$%^&*()-_=+[]{};:,./<>?~|\\"

# ---------------- Main App ----------------
class PasswordApp:
    def __init__(self, root):
        self.root = root
        root.title("Password Generator")
        root.geometry("500x550")
        root.minsize(400, 550)

        # Title
        self.title_label = ttk.Label(root, text="Password Generator", font=("Segoe UI", 16, "bold"))
        self.title_label.pack(pady=10)

        # Input frame
        self.input_frame = ttk.Frame(root, padding=10)
        self.input_frame.pack(fill="x")

        # Total Length
        ttk.Label(self.input_frame, text="Total Password Length:").pack(anchor="w")
        self.length_var = tk.StringVar()
        ttk.Entry(self.input_frame, textvariable=self.length_var).pack(fill="x", pady=3)

        # Uppercase Length
        ttk.Label(self.input_frame, text="Length of Uppercase Letters:").pack(anchor="w", pady=(6, 0))
        self.upper_len_var = tk.StringVar(value="0")
        ttk.Entry(self.input_frame, textvariable=self.upper_len_var).pack(fill="x", pady=3)

        # Lowercase Length
        ttk.Label(self.input_frame, text="Length of Lowercase Letters:").pack(anchor="w", pady=(6, 0))
        self.lower_len_var = tk.StringVar(value="0")
        ttk.Entry(self.input_frame, textvariable=self.lower_len_var).pack(fill="x", pady=3)

        # Number Length
        ttk.Label(self.input_frame, text="Length of Numbers:").pack(anchor="w", pady=(6, 0))
        self.number_len_var = tk.StringVar(value="0")
        ttk.Entry(self.input_frame, textvariable=self.number_len_var).pack(fill="x", pady=3)

        # Symbol Length
        ttk.Label(self.input_frame, text="Length of Symbols:").pack(anchor="w", pady=(6, 0))
        self.symbol_len_var = tk.StringVar(value="0")
        ttk.Entry(self.input_frame, textvariable=self.symbol_len_var).pack(fill="x", pady=3)

        # Buttons
        self.btn_frame = ttk.Frame(root, padding=10)
        self.btn_frame.pack(fill="x", pady=12)

        self.generate_btn = ttk.Button(self.btn_frame, text="Generate Password", command=self.generate_password)
        self.generate_btn.pack(side="left", padx=5)

        self.copy_btn = ttk.Button(self.btn_frame, text="Copy Password", command=self.copy_password)
        self.copy_btn.pack(side="left", padx=5)

        # Output area
        self.output_frame = ttk.Frame(root, padding=10)
        self.output_frame.pack(fill="x")

        ttk.Label(self.output_frame, text="Generated Password:", font=("Segoe UI", 12)).pack(anchor="w")
        self.password_var = tk.StringVar(value="")
        ttk.Entry(self.output_frame, textvariable=self.password_var, font=("Segoe UI", 12)).pack(fill="x", pady=5)

        # Status bar
        self.status_var = tk.StringVar(value="Ready.")
        self.status_label = ttk.Label(root, textvariable=self.status_var, anchor="w")
        self.status_label.pack(fill="x", padx=10, pady=(6, 6))

        # Keyboard shortcuts
        root.bind("<Return>", lambda e: self.generate_password())
        root.bind("<Control-z>", lambda e: self.go_back())
        root.bind("<Control-n>", lambda e: self.change_something())

        # Store last password
        self.last_password = ""

    # ---------------- Generate Password ----------------
    def generate_password(self):
        self.password_var.set("")

        # Read numbers safely
        try:
            total_length = int(self.length_var.get())
            upper_len = int(self.upper_len_var.get())
            lower_len = int(self.lower_len_var.get())
            number_len = int(self.number_len_var.get())
            symbol_len = int(self.symbol_len_var.get())
        except ValueError:
            self.status_var.set("Enter valid numbers!")
            return

        # Validate lengths
        if upper_len + lower_len + number_len + symbol_len > total_length:
            self.status_var.set("Sum of lengths > total length!")
            return

        password_chars = []

        # Add uppercase
        for i in range(upper_len):
            password_chars.append(random.choice(UPPERCASE))

        # Add lowercase
        for i in range(lower_len):
            password_chars.append(random.choice(LOWERCASE))

        # Add digits
        for i in range(number_len):
            password_chars.append(random.choice(DIGITS))

        # Add symbols
        for i in range(symbol_len):
            password_chars.append(random.choice(SYMBOLS))

        # Add remaining characters
        remaining = total_length - len(password_chars)

        pool = ""

        if upper_len == 0:
            pool += UPPERCASE
        if lower_len == 0:
            pool += LOWERCASE
        if number_len == 0:
            pool += DIGITS
        if symbol_len == 0:
            pool += SYMBOLS

        if pool == "":
            pool = UPPERCASE + LOWERCASE + DIGITS + SYMBOLS

        for i in range(remaining):
            password_chars.append(random.choice(pool))

        # Shuffle
        random.shuffle(password_chars)

        password = ""
        for ch in password_chars:
            password += ch

        self.last_password = password
        self.password_var.set(password)

        # Strength text
        strength = self.get_strength_label(password)
        self.status_var.set("Password Generated! Strength: " + strength)

    # ---------------- Undo Password (Ctrl+Z) ----------------
    def go_back(self):
        if self.last_password != "":
            self.password_var.set(self.last_password)
            self.status_var.set("Reverted to last password.")
        else:
            self.status_var.set("No previous password.")

    # ---------------- Ctrl+N ----------------
    def change_something(self):
        self.generate_password()
        self.status_var.set("Password changed with Ctrl+N!")

    # ---------------- Copy Password ----------------
    def copy_password(self):
        password = self.password_var.get()
        if password != "":
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            self.status_var.set("Password copied!")
        else:
            self.status_var.set("Nothing to copy!")

    # ---------------- Strength Checker (Very Basic Style) ----------------
    def get_strength_label(self, password):

        # Check lowercase
        has_lower = False
        for letter in password:
            if letter in LOWERCASE:
                has_lower = True
                break

        # Check uppercase
        has_upper = False
        for letter in password:
            if letter in UPPERCASE:
                has_upper = True
                break

        # Check digits
        has_digit = False
        for letter in password:
            if letter in DIGITS:
                has_digit = True
                break

        # Check symbols
        has_symbol = False
        for letter in password:
            if letter in SYMBOLS:
                has_symbol = True
                break

        # Check length
        if len(password) >= 12:
            is_long = True
        else:
            is_long = False

        # Count strength
        strength = 0
        if has_lower: strength += 1
        if has_upper: strength += 1
        if has_digit: strength += 1
        if has_symbol: strength += 1
        if is_long: strength += 1

        # Return rating
        if strength <= 1:
            return "Very Weak"
        elif strength == 2:
            return "Weak"
        elif strength == 3:
            return "Moderate"
        elif strength == 4:
            return "Good"
        elif strength ==5:
            return "Very Good"
        else:
            return "Very Good"


# ---------------- Run App ----------------
root = tk.Tk()
app = PasswordApp(root)
root.mainloop()
