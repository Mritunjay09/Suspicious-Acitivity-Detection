"""
Suspicious Activity Detection - Registration Page
Modern dark-themed registration form
"""
import tkinter as tk
from tkinter import font as tkfont
from tkinter import messagebox as ms
import sqlite3
from PIL import Image, ImageTk, ImageEnhance
import re
import random
import os
import sys

# ─── Paths ──────────────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PYTHON_EXE = sys.executable
DB_PATH    = os.path.join(SCRIPT_DIR, 'evaluation.db')

# ─── Color Palette ─────────────────────────────────────────────
BG_DARK      = "#0a0e17"
BG_CARD      = "#111827"
ACCENT_CYAN  = "#00d4ff"
ACCENT_PURPLE= "#8b5cf6"
TEXT_PRIMARY  = "#f1f5f9"
TEXT_SECONDARY= "#94a3b8"
TEXT_MUTED    = "#64748b"
BORDER       = "#1e293b"
INPUT_BG     = "#0f172a"
INPUT_BORDER = "#334155"
BTN_PRIMARY  = "#6d28d9"
BTN_PRIMARY_HV = "#5b21b6"
ERROR_RED    = "#ef4444"
SUCCESS_GREEN= "#22c55e"

# Database init
db = sqlite3.connect(DB_PATH)
cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS registration"
               "(Fullname TEXT, address TEXT, username TEXT, Email TEXT, "
               "Phoneno TEXT, Gender TEXT, age TEXT, password TEXT)")
db.commit()
db.close()


class RegistrationWindow:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Register — Suspicious Activity Detection")
        self.window.configure(bg=BG_DARK)

        # Window size
        win_w, win_h = 650, 850
        screen_w = self.window.winfo_screenwidth()
        screen_h = self.window.winfo_screenheight()
        x = (screen_w - win_w) // 2
        y = (screen_h - win_h) // 2
        self.window.geometry(f"{win_w}x{win_h}+{x}+{y}")
        self.window.resizable(False, False)

        # Variables
        self.fullname = tk.StringVar()
        self.address  = tk.StringVar()
        self.username = tk.StringVar()
        self.email    = tk.StringVar()
        self.phone    = tk.StringVar()
        self.gender   = tk.IntVar(value=0)
        self.age      = tk.StringVar()
        self.password = tk.StringVar()
        self.password_confirm = tk.StringVar()

        self._build_ui()
        self.window.mainloop()

    def _build_ui(self):
        # ── Background ──
        try:
            img = Image.open(os.path.join(SCRIPT_DIR, 'register.jpg'))
            img = img.resize((650, 850), Image.LANCZOS)
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(0.2)
            self.bg_photo = ImageTk.PhotoImage(img)
            bg_label = tk.Label(self.window, image=self.bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except:
            pass

        # ── Scrollable Card ──
        card = tk.Frame(self.window, bg=BG_CARD, padx=40, pady=25)
        card.place(relx=0.5, rely=0.5, anchor="center")

        # Title
        tk.Label(card, text="📝", font=("Helvetica", 32), bg=BG_CARD).pack(pady=(0, 2))
        tk.Label(card, text="Create Account", font=("Helvetica", 24, "bold"),
                 bg=BG_CARD, fg=TEXT_PRIMARY).pack(pady=(0, 2))
        tk.Label(card, text="Join the surveillance network",
                 font=("Helvetica", 10), bg=BG_CARD, fg=TEXT_MUTED).pack(pady=(0, 15))

        # ── Form Fields ──
        # Row 1: Full Name + Username
        row1 = tk.Frame(card, bg=BG_CARD)
        row1.pack(fill="x", pady=3)
        self._field(row1, "FULL NAME", self.fullname, side="left")
        self._field(row1, "USERNAME", self.username, side="right")

        # Row 2: Email
        self._field_full(card, "EMAIL ADDRESS", self.email)

        # Row 3: Address
        self._field_full(card, "ADDRESS", self.address)

        # Row 4: Phone + Age
        row4 = tk.Frame(card, bg=BG_CARD)
        row4.pack(fill="x", pady=3)
        self._field(row4, "PHONE (10 DIGITS)", self.phone, side="left")
        self._field(row4, "AGE", self.age, side="right")

        # Row 5: Gender
        gender_frame = tk.Frame(card, bg=BG_CARD)
        gender_frame.pack(fill="x", pady=(5, 3))
        tk.Label(gender_frame, text="GENDER", font=("Helvetica", 9, "bold"),
                 bg=BG_CARD, fg=TEXT_SECONDARY).pack(anchor="w")

        radio_frame = tk.Frame(gender_frame, bg=INPUT_BG, padx=10, pady=8)
        radio_frame.pack(fill="x", pady=(4, 0))
        tk.Radiobutton(radio_frame, text="Male", variable=self.gender, value=1,
                        bg=INPUT_BG, fg=TEXT_PRIMARY, selectcolor=INPUT_BG,
                        activebackground=INPUT_BG, activeforeground=ACCENT_CYAN,
                        font=("Helvetica", 11)).pack(side="left", padx=(5, 20))
        tk.Radiobutton(radio_frame, text="Female", variable=self.gender, value=2,
                        bg=INPUT_BG, fg=TEXT_PRIMARY, selectcolor=INPUT_BG,
                        activebackground=INPUT_BG, activeforeground=ACCENT_CYAN,
                        font=("Helvetica", 11)).pack(side="left", padx=5)

        # Row 6: Password + Confirm
        row6 = tk.Frame(card, bg=BG_CARD)
        row6.pack(fill="x", pady=3)
        self._field(row6, "PASSWORD", self.password, side="left", show="●")
        self._field(row6, "CONFIRM PASSWORD", self.password_confirm, side="right", show="●")

        # Password hint
        tk.Label(card, text="Min 6 chars · 1 uppercase · 1 number · 1 symbol ($@#%)",
                 font=("Helvetica", 8), bg=BG_CARD, fg=TEXT_MUTED, anchor="w").pack(fill="x", pady=(0, 10))

        # Register button
        reg_btn = tk.Button(card, text="CREATE ACCOUNT", font=("Helvetica", 14, "bold"),
                            bg=BTN_PRIMARY, fg="white", bd=0, pady=12,
                            cursor="hand2", command=self._insert,
                            activebackground=BTN_PRIMARY_HV, activeforeground="white",
                            relief="flat", width=30)
        reg_btn.pack(pady=(8, 8))
        reg_btn.bind("<Enter>", lambda e: reg_btn.config(bg=BTN_PRIMARY_HV))
        reg_btn.bind("<Leave>", lambda e: reg_btn.config(bg=BTN_PRIMARY))

        # Back to login link
        back_btn = tk.Button(card, text="Already have an account? Sign In",
                             font=("Helvetica", 10), bg=BG_CARD, fg=ACCENT_CYAN,
                             bd=0, cursor="hand2", command=self._go_login,
                             activebackground=BG_CARD, activeforeground="white")
        back_btn.pack(pady=(0, 5))

    def _field(self, parent, label, var, side="left", show=""):
        frame = tk.Frame(parent, bg=BG_CARD)
        frame.pack(side=side, fill="x", expand=True, padx=(0, 5) if side == "left" else (5, 0))

        tk.Label(frame, text=label, font=("Helvetica", 9, "bold"),
                 bg=BG_CARD, fg=TEXT_SECONDARY, anchor="w").pack(fill="x")

        entry_border = tk.Frame(frame, bg=INPUT_BORDER, padx=1, pady=1)
        entry_border.pack(fill="x", pady=(2, 0))
        entry = tk.Entry(entry_border, textvariable=var, font=("Helvetica", 12),
                         bg=INPUT_BG, fg=TEXT_PRIMARY, bd=0, insertbackground=ACCENT_CYAN,
                         show=show if show else "")
        entry.pack(fill="x", ipady=7, padx=8)

        entry.bind("<FocusIn>", lambda e, eb=entry_border: eb.config(bg=ACCENT_PURPLE))
        entry.bind("<FocusOut>", lambda e, eb=entry_border: eb.config(bg=INPUT_BORDER))

    def _field_full(self, parent, label, var, show=""):
        frame = tk.Frame(parent, bg=BG_CARD)
        frame.pack(fill="x", pady=3)

        tk.Label(frame, text=label, font=("Helvetica", 9, "bold"),
                 bg=BG_CARD, fg=TEXT_SECONDARY, anchor="w").pack(fill="x")

        entry_border = tk.Frame(frame, bg=INPUT_BORDER, padx=1, pady=1)
        entry_border.pack(fill="x", pady=(2, 0))
        entry = tk.Entry(entry_border, textvariable=var, font=("Helvetica", 12),
                         bg=INPUT_BG, fg=TEXT_PRIMARY, bd=0, insertbackground=ACCENT_CYAN,
                         show=show if show else "")
        entry.pack(fill="x", ipady=7, padx=8)

        entry.bind("<FocusIn>", lambda e, eb=entry_border: eb.config(bg=ACCENT_PURPLE))
        entry.bind("<FocusOut>", lambda e, eb=entry_border: eb.config(bg=INPUT_BORDER))

    def _password_check(self, passwd):
        special = ['$', '@', '#', '%']
        if len(passwd) < 6:
            return False, "Password must be at least 6 characters"
        if len(passwd) > 20:
            return False, "Password must be 20 characters or less"
        if not any(c.isdigit() for c in passwd):
            return False, "Password needs at least one number"
        if not any(c.isupper() for c in passwd):
            return False, "Password needs at least one uppercase letter"
        if not any(c.islower() for c in passwd):
            return False, "Password needs at least one lowercase letter"
        if not any(c in special for c in passwd):
            return False, "Password needs at least one symbol ($@#%)"
        return True, "OK"

    def _insert(self):
        fname = self.fullname.get().strip()
        addr  = self.address.get().strip()
        un    = self.username.get().strip()
        email = self.email.get().strip()
        phone = self.phone.get().strip()
        gender = self.gender.get()
        age_str = self.age.get().strip()
        pwd   = self.password.get()
        cnpwd = self.password_confirm.get()

        # Validations
        if not fname or fname.isdigit():
            ms.showinfo("Validation", "Please enter a valid name")
            return
        if not addr:
            ms.showinfo("Validation", "Please enter your address")
            return
        if not un:
            ms.showinfo("Validation", "Please enter a username")
            return

        email_regex = r'^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'
        if not email or not re.search(email_regex, email):
            ms.showinfo("Validation", "Please enter a valid email address")
            return
        if len(phone) != 10 or not phone.isdigit():
            ms.showinfo("Validation", "Please enter a valid 10-digit phone number")
            return

        try:
            age_val = int(age_str)
            if age_val <= 0 or age_val > 100:
                ms.showinfo("Validation", "Please enter a valid age (1-100)")
                return
        except ValueError:
            ms.showinfo("Validation", "Please enter a valid age")
            return

        if gender == 0:
            ms.showinfo("Validation", "Please select your gender")
            return

        valid, msg = self._password_check(pwd)
        if not valid:
            ms.showinfo("Validation", msg)
            return
        if pwd != cnpwd:
            ms.showinfo("Validation", "Passwords do not match")
            return

        # Check existing user
        try:
            with sqlite3.connect(DB_PATH) as conn:
                c = conn.cursor()
                c.execute('SELECT * FROM registration WHERE username = ?', (un,))
                if c.fetchall():
                    ms.showerror('Error', 'Username already taken. Try a different one.')
                    return

                c.execute('INSERT INTO registration(Fullname, address, username, Email, '
                          'Phoneno, Gender, age, password) VALUES(?,?,?,?,?,?,?,?)',
                          (fname, addr, un, email, phone, str(gender), age_str, pwd))
                conn.commit()

            ms.showinfo('Success', 'Account created successfully!')
            self.window.destroy()
            from subprocess import call
            call([PYTHON_EXE, os.path.join(SCRIPT_DIR, 'suspicious_login.py')])

        except Exception as e:
            ms.showerror('Database Error', f'An error occurred: {str(e)}')

    def _go_login(self):
        self.window.destroy()
        from subprocess import call
        call([PYTHON_EXE, os.path.join(SCRIPT_DIR, 'suspicious_login.py')])


if __name__ == "__main__":
    RegistrationWindow()