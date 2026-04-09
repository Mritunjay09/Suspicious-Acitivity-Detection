"""
Suspicious Activity Detection - Main Landing Page
Modern dark-themed UI with animated hover effects
"""
import tkinter as tk
from tkinter import font as tkfont
from PIL import Image, ImageTk, ImageFilter, ImageDraw
import os
import sys
import time

# ─── Paths ──────────────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PYTHON_EXE = sys.executable

# ─── Color Palette ─────────────────────────────────────────────
BG_DARK      = "#0a0e17"
BG_CARD      = "#111827"
BG_CARD_HOVER= "#1a2337"
ACCENT_CYAN  = "#00d4ff"
ACCENT_BLUE  = "#3b82f6"
ACCENT_PURPLE= "#8b5cf6"
ACCENT_RED   = "#ef4444"
TEXT_PRIMARY  = "#f1f5f9"
TEXT_SECONDARY= "#94a3b8"
TEXT_MUTED    = "#64748b"
BORDER_COLOR = "#1e293b"
BTN_LOGIN_BG = "#0ea5e9"
BTN_LOGIN_HV = "#0284c7"
BTN_REG_BG   = "#6d28d9"
BTN_REG_HV   = "#5b21b6"
BTN_EXIT_BG  = "#dc2626"
BTN_EXIT_HV  = "#b91c1c"


class SuspiciousActivityApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Suspicious Activity Detection System")
        self.root.configure(bg=BG_DARK)

        # Fullscreen
        w = self.root.winfo_screenwidth()
        h = self.root.winfo_screenheight()
        self.root.geometry(f"{w}x{h}+0+0")
        try:
            self.root.attributes('-zoomed', True)
        except:
            pass

        self.w, self.h = w, h
        self._setup_fonts()
        self._build_background()
        self._build_ui()
        self.root.mainloop()

    # ─── Fonts ─────────────────────────────────────────────────
    def _setup_fonts(self):
        self.font_title    = tkfont.Font(family="Helvetica", size=42, weight="bold")
        self.font_subtitle = tkfont.Font(family="Helvetica", size=16)
        self.font_btn      = tkfont.Font(family="Helvetica", size=18, weight="bold")
        self.font_small    = tkfont.Font(family="Helvetica", size=12)
        self.font_badge    = tkfont.Font(family="Helvetica", size=10, weight="bold")

    # ─── Background ───────────────────────────────────────────
    def _build_background(self):
        try:
            img = Image.open(os.path.join(SCRIPT_DIR, 'new5.jpg'))
            img = img.resize((self.w, self.h), Image.LANCZOS)
            # Darken the image
            from PIL import ImageEnhance
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(0.3)
            self.bg_photo = ImageTk.PhotoImage(img)
            bg_label = tk.Label(self.root, image=self.bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except:
            pass

    # ─── UI Layout ────────────────────────────────────────────
    def _build_ui(self):
        # ── Top Bar ──
        top_bar = tk.Frame(self.root, bg="#0f172a", height=60)
        top_bar.pack(fill="x", side="top")
        top_bar.pack_propagate(False)

        # Status indicator (green dot)
        status_frame = tk.Frame(top_bar, bg="#0f172a")
        status_frame.pack(side="left", padx=20)

        canvas_dot = tk.Canvas(status_frame, width=12, height=12, bg="#0f172a", highlightthickness=0)
        canvas_dot.pack(side="left", padx=(0, 8), pady=24)
        canvas_dot.create_oval(2, 2, 10, 10, fill="#22c55e", outline="#22c55e")

        tk.Label(status_frame, text="SYSTEM ONLINE", font=self.font_badge,
                 bg="#0f172a", fg="#22c55e").pack(side="left", pady=24)

        # Title in top bar
        tk.Label(top_bar, text="🛡️  S.A.D. — Surveillance Analysis & Detection",
                 font=("Helvetica", 14, "bold"), bg="#0f172a", fg=TEXT_SECONDARY).pack(side="right", padx=20)

        # ── Center Content ──
        center = tk.Frame(self.root, bg=BG_DARK)
        center.place(relx=0.5, rely=0.5, anchor="center")

        # Big Title
        title_frame = tk.Frame(center, bg=BG_DARK)
        title_frame.pack(pady=(0, 5))

        tk.Label(title_frame, text="SUSPICIOUS ACTIVITY",
                 font=self.font_title, bg=BG_DARK, fg=ACCENT_CYAN).pack()

        tk.Label(title_frame, text="DETECTION SYSTEM",
                 font=tkfont.Font(family="Helvetica", size=38, weight="bold"),
                 bg=BG_DARK, fg=TEXT_PRIMARY).pack()

        # Divider line
        divider = tk.Canvas(center, width=400, height=3, bg=BG_DARK, highlightthickness=0)
        divider.pack(pady=15)
        divider.create_rectangle(0, 0, 400, 3, fill=ACCENT_CYAN, outline="")

        # Subtitle
        tk.Label(center, text="Real-time ML-powered surveillance for threat detection & alert generation",
                 font=self.font_subtitle, bg=BG_DARK, fg=TEXT_SECONDARY).pack(pady=(0, 40))

        # ── Buttons Row ──
        btn_frame = tk.Frame(center, bg=BG_DARK)
        btn_frame.pack(pady=10)

        self._create_button(btn_frame, "🔐  LOGIN", BTN_LOGIN_BG, BTN_LOGIN_HV, self._login, 0)
        self._create_button(btn_frame, "📝  REGISTER", BTN_REG_BG, BTN_REG_HV, self._register, 1)
        self._create_button(btn_frame, "✕  EXIT", BTN_EXIT_BG, BTN_EXIT_HV, self._exit, 2)

        # ── Bottom Info Cards ──
        info_frame = tk.Frame(center, bg=BG_DARK)
        info_frame.pack(pady=(50, 0))

        cards_data = [
            ("🎥", "Real-Time Monitoring", "Continuous CCTV analysis"),
            ("🧠", "CNN Deep Learning", "Trained anomaly detection"),
            ("🔔", "Instant Alerts", "Email notifications on threats"),
        ]
        for i, (icon, title, desc) in enumerate(cards_data):
            self._create_info_card(info_frame, icon, title, desc, i)

    # ─── Styled Button ───────────────────────────────────────
    def _create_button(self, parent, text, bg_color, hover_color, command, col):
        btn = tk.Button(parent, text=text, font=self.font_btn,
                        bg=bg_color, fg="white", activebackground=hover_color,
                        activeforeground="white", bd=0, padx=35, pady=14,
                        cursor="hand2", command=command, relief="flat")
        btn.grid(row=0, column=col, padx=12)

        btn.bind("<Enter>", lambda e, b=btn, c=hover_color: b.config(bg=c))
        btn.bind("<Leave>", lambda e, b=btn, c=bg_color: b.config(bg=c))

    # ─── Info Card ────────────────────────────────────────────
    def _create_info_card(self, parent, icon, title, desc, col):
        card = tk.Frame(parent, bg=BG_CARD, bd=0, padx=25, pady=18)
        card.grid(row=0, column=col, padx=10)

        tk.Label(card, text=icon, font=("Helvetica", 28), bg=BG_CARD).pack()
        tk.Label(card, text=title, font=("Helvetica", 13, "bold"),
                 bg=BG_CARD, fg=TEXT_PRIMARY).pack(pady=(6, 2))
        tk.Label(card, text=desc, font=("Helvetica", 10),
                 bg=BG_CARD, fg=TEXT_MUTED).pack()

        # Hover effect
        def on_enter(e):
            card.config(bg=BG_CARD_HOVER)
            for child in card.winfo_children():
                child.config(bg=BG_CARD_HOVER)
        def on_leave(e):
            card.config(bg=BG_CARD)
            for child in card.winfo_children():
                child.config(bg=BG_CARD)

        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)

    # ─── Actions ──────────────────────────────────────────────
    def _login(self):
        from subprocess import Popen
        Popen([PYTHON_EXE, os.path.join(SCRIPT_DIR, "suspicious_login.py")])

    def _register(self):
        from subprocess import Popen
        Popen([PYTHON_EXE, os.path.join(SCRIPT_DIR, "suspicious_registration.py")])

    def _exit(self):
        self.root.destroy()


if __name__ == "__main__":
    SuspiciousActivityApp()