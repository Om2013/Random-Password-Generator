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