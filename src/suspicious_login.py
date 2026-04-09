"""
Suspicious Activity Detection - Login Page
Modern dark-themed login form with glassmorphism style
"""
import tkinter as tk
from tkinter import font as tkfont
from tkinter import messagebox as ms
import sqlite3
from PIL import Image, ImageTk, ImageEnhance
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
ACCENT_BLUE  = "#3b82f6"
TEXT_PRIMARY  = "#f1f5f9"
TEXT_SECONDARY= "#94a3b8"
TEXT_MUTED    = "#64748b"
BORDER       = "#1e293b"
INPUT_BG     = "#0f172a"
INPUT_BORDER = "#334155"
BTN_PRIMARY  = "#0ea5e9"
BTN_PRIMARY_HV = "#0284c7"
BTN_SECONDARY  = "#6d28d9"
BTN_SECONDARY_HV = "#5b21b6"
ERROR_RED    = "#ef4444"
SUCCESS_GREEN= "#22c55e"


class LoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Login — Suspicious Activity Detection")
        self.root.configure(bg=BG_DARK)

        w = self.root.winfo_screenwidth()
        h = self.root.winfo_screenheight()
        self.root.geometry(f"{w}x{h}+0+0")
        try:
            self.root.attributes('-zoomed', True)
        except:
            pass

        self.w, self.h = w, h
        self.username = tk.StringVar()
        self.password = tk.StringVar()

        self._build_background()
        self._build_ui()
        self.root.mainloop()

    def _build_background(self):
        try:
            img = Image.open(os.path.join(SCRIPT_DIR, '1.jpg'))
            img = img.resize((self.w, self.h), Image.LANCZOS)
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(0.25)
            self.bg_photo = ImageTk.PhotoImage(img)
            bg_label = tk.Label(self.root, image=self.bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except:
            pass

    def _build_ui(self):
        # ── Top bar ──
        top_bar = tk.Frame(self.root, bg="#0f172a", height=50)
        top_bar.pack(fill="x", side="top")
        top_bar.pack_propagate(False)

        back_btn = tk.Button(top_bar, text="← Back to Home", font=("Helvetica", 11),
                             bg="#0f172a", fg=TEXT_SECONDARY, bd=0, cursor="hand2",
                             activebackground="#0f172a", activeforeground=ACCENT_CYAN,
                             command=self._back_home)
        back_btn.pack(side="left", padx=20, pady=12)

        tk.Label(top_bar, text="🔐 Secure Login", font=("Helvetica", 12, "bold"),
                 bg="#0f172a", fg=ACCENT_CYAN).pack(side="right", padx=20)

        # ── Center Card ──
        card = tk.Frame(self.root, bg=BG_CARD, padx=50, pady=40)
        card.place(relx=0.5, rely=0.5, anchor="center")

        # Shield icon
        tk.Label(card, text="🛡️", font=("Helvetica", 48), bg=BG_CARD).pack(pady=(0, 5))

        # Title
        tk.Label(card, text="Welcome Back", font=("Helvetica", 28, "bold"),
                 bg=BG_CARD, fg=TEXT_PRIMARY).pack(pady=(0, 3))
        tk.Label(card, text="Sign in to access the surveillance system",
                 font=("Helvetica", 12), bg=BG_CARD, fg=TEXT_MUTED).pack(pady=(0, 30))

        # Username field
        self._create_field(card, "USERNAME", self.username, show="")

        # Password field
        self._create_field(card, "PASSWORD", self.password, show="●")

        # Login button
        login_btn = tk.Button(card, text="SIGN IN", font=("Helvetica", 15, "bold"),
                              bg=BTN_PRIMARY, fg="white", bd=0, padx=40, pady=12,
                              cursor="hand2", command=self._login,
                              activebackground=BTN_PRIMARY_HV, activeforeground="white",
                              relief="flat", width=25)
        login_btn.pack(pady=(25, 12))
        login_btn.bind("<Enter>", lambda e: login_btn.config(bg=BTN_PRIMARY_HV))
        login_btn.bind("<Leave>", lambda e: login_btn.config(bg=BTN_PRIMARY))

        # Divider
        div_frame = tk.Frame(card, bg=BG_CARD)
        div_frame.pack(pady=10, fill="x")
        tk.Frame(div_frame, bg=BORDER, height=1).pack(side="left", fill="x", expand=True)
        tk.Label(div_frame, text="  OR  ", bg=BG_CARD, fg=TEXT_MUTED,
                 font=("Helvetica", 10)).pack(side="left")
        tk.Frame(div_frame, bg=BORDER, height=1).pack(side="left", fill="x", expand=True)

        # Register button
        reg_btn = tk.Button(card, text="CREATE NEW ACCOUNT", font=("Helvetica", 13, "bold"),
                            bg=BG_DARK, fg=ACCENT_CYAN, bd=1, padx=40, pady=10,
                            cursor="hand2", command=self._register,
                            activebackground="#1e293b", activeforeground=ACCENT_CYAN,
                            relief="flat", width=25)
        reg_btn.pack(pady=(5, 0))
        reg_btn.bind("<Enter>", lambda e: reg_btn.config(bg="#1e293b"))
        reg_btn.bind("<Leave>", lambda e: reg_btn.config(bg=BG_DARK))

    def _create_field(self, parent, label_text, var, show=""):
        frame = tk.Frame(parent, bg=BG_CARD)
        frame.pack(fill="x", pady=8)

        tk.Label(frame, text=label_text, font=("Helvetica", 10, "bold"),
                 bg=BG_CARD, fg=TEXT_SECONDARY, anchor="w").pack(fill="x")

        entry_frame = tk.Frame(frame, bg=INPUT_BORDER, padx=1, pady=1)
        entry_frame.pack(fill="x", pady=(4, 0))

        entry = tk.Entry(entry_frame, textvariable=var, font=("Helvetica", 14),
                         bg=INPUT_BG, fg=TEXT_PRIMARY, bd=0, insertbackground=ACCENT_CYAN,
                         relief="flat", show=show if show else "")
        entry.pack(fill="x", ipady=10, padx=10)

        # Focus effects
        def on_focus_in(e):
            entry_frame.config(bg=ACCENT_CYAN)
        def on_focus_out(e):
            entry_frame.config(bg=INPUT_BORDER)

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)

    def _login(self):
        try:
            with sqlite3.connect(DB_PATH) as db:
                c = db.cursor()
                c.execute("CREATE TABLE IF NOT EXISTS registration"
                          "(Fullname TEXT, address TEXT, username TEXT, Email TEXT, "
                          "Phoneno TEXT, Gender TEXT, age TEXT, password TEXT)")
                db.commit()

                c.execute('SELECT * FROM registration WHERE username = ? and password = ?',
                          (self.username.get(), self.password.get()))
                result = c.fetchall()

                if result:
                    ms.showinfo("Success", "Login successful! Launching detection system...")
                    self.root.destroy()
                    from subprocess import call
                    call([PYTHON_EXE, os.path.join(SCRIPT_DIR, 'GUI_Master.py')])
                else:
                    ms.showerror('Authentication Failed',
                                 'Invalid username or password.\nPlease try again or create a new account.')
        except Exception as e:
            ms.showerror('Database Error', f'An error occurred: {str(e)}')

    def _register(self):
        from subprocess import Popen
        Popen([PYTHON_EXE, os.path.join(SCRIPT_DIR, "suspicious_registration.py")])

    def _back_home(self):
        self.root.destroy()


if __name__ == "__main__":
    LoginWindow()