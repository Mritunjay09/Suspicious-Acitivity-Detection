"""
Suspicious Activity Detection - Main Detection Dashboard
Modern dark-themed surveillance control panel
"""
import tkinter as tk
from tkinter import font as tkfont
from PIL import Image, ImageTk, ImageEnhance
import csv
from datetime import date, datetime
import time
import numpy as np
import cv2
from tkinter.filedialog import askopenfilename
from tkinter import messagebox as ms
import os
import sys
import shutil

# ─── Paths ──────────────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PYTHON_EXE = sys.executable

# ─── Color Palette ─────────────────────────────────────────────
BG_DARK       = "#0a0e17"
BG_PANEL      = "#0f172a"
BG_CARD       = "#111827"
BG_CARD_HOVER = "#1a2337"
ACCENT_CYAN   = "#00d4ff"
ACCENT_BLUE   = "#3b82f6"
ACCENT_GREEN  = "#22c55e"
ACCENT_RED    = "#ef4444"
ACCENT_YELLOW = "#f59e0b"
ACCENT_PURPLE = "#8b5cf6"
TEXT_PRIMARY   = "#f1f5f9"
TEXT_SECONDARY = "#94a3b8"
TEXT_MUTED     = "#64748b"
BORDER         = "#1e293b"
INPUT_BG       = "#0f172a"


class DetectionDashboard:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Detection Dashboard — Suspicious Activity Detection")
        self.root.configure(bg=BG_DARK)

        w = self.root.winfo_screenwidth()
        h = self.root.winfo_screenheight()
        self.root.geometry(f"{w}x{h}+0+0")
        try:
            self.root.attributes('-zoomed', True)
        except:
            pass

        self.w, self.h = w, h
        self.fn = ""
        self.is_analyzing = False
        self.video_label = None
        self.status_label = None
        self.frame_count_label = None
        self.result_label = None

        self._build_background()
        self._build_ui()
        self.root.mainloop()

    def _build_background(self):
        try:
            img = Image.open(os.path.join(SCRIPT_DIR, 'back5.jpg'))
            img = img.resize((self.w, self.h), Image.LANCZOS)
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(0.15)
            self.bg_photo = ImageTk.PhotoImage(img)
            bg_label = tk.Label(self.root, image=self.bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except:
            pass

    def _build_ui(self):
        # ════════════════════════════════════════════════════════
        # TOP BAR
        # ════════════════════════════════════════════════════════
        top_bar = tk.Frame(self.root, bg=BG_PANEL, height=55)
        top_bar.pack(fill="x", side="top")
        top_bar.pack_propagate(False)

        # Left: Logo & Title
        left_top = tk.Frame(top_bar, bg=BG_PANEL)
        left_top.pack(side="left", padx=15)

        tk.Label(left_top, text="🛡️", font=("Helvetica", 20),
                 bg=BG_PANEL).pack(side="left", padx=(0, 8))
        tk.Label(left_top, text="S.A.D. CONTROL CENTER", font=("Helvetica", 14, "bold"),
                 bg=BG_PANEL, fg=ACCENT_CYAN).pack(side="left")

        # Right: Status + Time
        right_top = tk.Frame(top_bar, bg=BG_PANEL)
        right_top.pack(side="right", padx=15)

        self.time_label = tk.Label(right_top, text="", font=("Helvetica", 11),
                                   bg=BG_PANEL, fg=TEXT_SECONDARY)
        self.time_label.pack(side="right", padx=(15, 0))
        self._update_clock()

        # Status dot
        status_f = tk.Frame(right_top, bg=BG_PANEL)
        status_f.pack(side="right")
        dot_canvas = tk.Canvas(status_f, width=10, height=10, bg=BG_PANEL, highlightthickness=0)
        dot_canvas.pack(side="left", padx=(0, 5), pady=22)
        dot_canvas.create_oval(1, 1, 9, 9, fill=ACCENT_GREEN, outline=ACCENT_GREEN)
        tk.Label(status_f, text="READY", font=("Helvetica", 10, "bold"),
                 bg=BG_PANEL, fg=ACCENT_GREEN).pack(side="left")

        # ════════════════════════════════════════════════════════
        # MAIN LAYOUT: Sidebar (left) + Video Area (center)
        # ════════════════════════════════════════════════════════
        main_area = tk.Frame(self.root, bg=BG_DARK)
        main_area.pack(fill="both", expand=True, padx=10, pady=10)

        # ── Left Sidebar ──
        sidebar = tk.Frame(main_area, bg=BG_CARD, width=280)
        sidebar.pack(side="left", fill="y", padx=(0, 10))
        sidebar.pack_propagate(False)

        # Sidebar header
        tk.Label(sidebar, text="⚙️  CONTROL PANEL", font=("Helvetica", 12, "bold"),
                 bg=BG_CARD, fg=TEXT_PRIMARY, anchor="w").pack(fill="x", padx=20, pady=(20, 15))

        # Divider
        tk.Frame(sidebar, bg=BORDER, height=1).pack(fill="x", padx=15)

        # Action buttons
        actions = [
            ("🎬  Load Video File", ACCENT_BLUE, "#2563eb", self._video_verify),
            ("🔍  Start Detection", ACCENT_GREEN, "#16a34a", self._video_verify),
            ("📊  Train Model", ACCENT_PURPLE, "#7c3aed", self._train_model),
        ]

        tk.Label(sidebar, text="ACTIONS", font=("Helvetica", 9, "bold"),
                 bg=BG_CARD, fg=TEXT_MUTED, anchor="w").pack(fill="x", padx=20, pady=(18, 8))

        for text, color, hover, cmd in actions:
            self._sidebar_button(sidebar, text, color, hover, cmd)

        # Spacer
        tk.Frame(sidebar, bg=BG_CARD, height=20).pack()
        tk.Frame(sidebar, bg=BORDER, height=1).pack(fill="x", padx=15)

        # Info section
        tk.Label(sidebar, text="SYSTEM INFO", font=("Helvetica", 9, "bold"),
                 bg=BG_CARD, fg=TEXT_MUTED, anchor="w").pack(fill="x", padx=20, pady=(15, 8))

        info_items = [
            ("Model", "CNN (Keras)"),
            ("Input Size", "64 × 64 px"),
            ("Classes", "Normal / Suspicious"),
            ("Alert", "Email Notification"),
        ]
        for label, value in info_items:
            self._info_row(sidebar, label, value)

        # Exit button at bottom
        tk.Frame(sidebar, bg=BG_CARD).pack(fill="both", expand=True)
        exit_btn = tk.Button(sidebar, text="✕  EXIT APPLICATION", font=("Helvetica", 11, "bold"),
                             bg=ACCENT_RED, fg="white", bd=0, pady=10,
                             cursor="hand2", command=self._close,
                             activebackground="#b91c1c", activeforeground="white", relief="flat")
        exit_btn.pack(fill="x", padx=15, pady=15)
        exit_btn.bind("<Enter>", lambda e: exit_btn.config(bg="#b91c1c"))
        exit_btn.bind("<Leave>", lambda e: exit_btn.config(bg=ACCENT_RED))

        # ── Right: Video Display Area ──
        right_area = tk.Frame(main_area, bg=BG_DARK)
        right_area.pack(side="left", fill="both", expand=True)

        # Video feed header
        vid_header = tk.Frame(right_area, bg=BG_CARD, height=40)
        vid_header.pack(fill="x", pady=(0, 5))
        vid_header.pack_propagate(False)

        tk.Label(vid_header, text="📹  LIVE FEED / VIDEO ANALYSIS",
                 font=("Helvetica", 11, "bold"), bg=BG_CARD, fg=TEXT_PRIMARY,
                 anchor="w").pack(side="left", padx=15, pady=8)

        self.status_label = tk.Label(vid_header, text="● No video loaded",
                                     font=("Helvetica", 10), bg=BG_CARD, fg=TEXT_MUTED)
        self.status_label.pack(side="right", padx=15)

        # Video canvas area
        video_frame = tk.Frame(right_area, bg="#050810", bd=2, relief="flat")
        video_frame.pack(fill="both", expand=True)

        # Placeholder text in center
        self.video_placeholder = tk.Label(video_frame,
            text="🎥\n\nNo video loaded\n\nClick 'Load Video File' or 'Start Detection'\nfrom the control panel to begin analysis",
            font=("Helvetica", 16), bg="#050810", fg=TEXT_MUTED, justify="center")
        self.video_placeholder.pack(expand=True)

        self.video_frame = video_frame
        self.video_label = tk.Label(video_frame, bg="#050810")

        # ── Bottom Stats Bar ──
        stats_bar = tk.Frame(right_area, bg=BG_CARD, height=55)
        stats_bar.pack(fill="x", pady=(5, 0))
        stats_bar.pack_propagate(False)

        stats = [
            ("FRAMES", "0"),
            ("STATUS", "Idle"),
            ("DETECTION", "—"),
            ("CONFIDENCE", "—"),
        ]
        for i, (label, value) in enumerate(stats):
            stat_frame = tk.Frame(stats_bar, bg=BG_CARD)
            stat_frame.pack(side="left", fill="y", padx=20, pady=8)

            tk.Label(stat_frame, text=label, font=("Helvetica", 8, "bold"),
                     bg=BG_CARD, fg=TEXT_MUTED).pack(anchor="w")

            val_label = tk.Label(stat_frame, text=value, font=("Helvetica", 14, "bold"),
                                 bg=BG_CARD, fg=ACCENT_CYAN)
            val_label.pack(anchor="w")

            if label == "FRAMES":
                self.frame_count_label = val_label
            elif label == "DETECTION":
                self.result_label = val_label

            if i < len(stats) - 1:
                tk.Frame(stats_bar, bg=BORDER, width=1).pack(side="left", fill="y", pady=10)

    def _sidebar_button(self, parent, text, bg_color, hover_color, command):
        btn = tk.Button(parent, text=text, font=("Helvetica", 12, "bold"),
                        bg=bg_color, fg="white", bd=0, pady=10,
                        cursor="hand2", command=command, anchor="w", padx=15,
                        activebackground=hover_color, activeforeground="white", relief="flat")
        btn.pack(fill="x", padx=15, pady=3)
        btn.bind("<Enter>", lambda e, b=btn, c=hover_color: b.config(bg=c))
        btn.bind("<Leave>", lambda e, b=btn, c=bg_color: b.config(bg=c))

    def _info_row(self, parent, label, value):
        row = tk.Frame(parent, bg=BG_CARD)
        row.pack(fill="x", padx=20, pady=2)
        tk.Label(row, text=label, font=("Helvetica", 10),
                 bg=BG_CARD, fg=TEXT_MUTED, anchor="w").pack(side="left")
        tk.Label(row, text=value, font=("Helvetica", 10, "bold"),
                 bg=BG_CARD, fg=TEXT_SECONDARY, anchor="e").pack(side="right")

    def _update_clock(self):
        now = datetime.now().strftime("%Y-%m-%d  %H:%M:%S")
        self.time_label.config(text=f"🕐 {now}")
        self.root.after(1000, self._update_clock)

    def _close(self):
        self.root.destroy()

    def _train_model(self):
        self.status_label.config(text="● Training model...", fg=ACCENT_YELLOW)
        self.root.update()
        try:
            import Train_FDD_cnn as TrainM
            result = TrainM.main()
            ms.showinfo("Training Complete", result)
            self.status_label.config(text="● Training complete", fg=ACCENT_GREEN)
        except Exception as e:
            ms.showerror("Training Error", f"Error: {str(e)}\n\nMake sure training data is in:\nsrc/dataset/suspicious/\nsrc/dataset/normal/")
            self.status_label.config(text="● Training failed", fg=ACCENT_RED)

    def _video_verify(self):
        fileName = askopenfilename(initialdir='/', title='Select Video File (.mp4)',
                                   filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")])
        if not fileName:
            return

        ext = fileName.rsplit('.', 1)[-1].lower()
        if ext != 'mp4':
            ms.showwarning("Invalid File", "Please select an .mp4 video file")
            return

        self.fn = fileName
        short_name = os.path.basename(fileName)
        self.status_label.config(text=f"● Analyzing: {short_name}", fg=ACCENT_YELLOW)

        # Remove placeholder
        self.video_placeholder.pack_forget()
        self.video_label.pack(expand=True)

        self._show_fdd_video(fileName)

    def _show_fdd_video(self, video_path):
        """Display FDD video with annotated bounding box and labels"""
        try:
            from keras.models import load_model
        except ImportError:
            from tensorflow.keras.models import load_model

        img_cols, img_rows = 64, 64

        model_path = os.path.join(SCRIPT_DIR, 'abnormalevent.h5')
        if not os.path.exists(model_path):
            ms.showerror("Model Not Found",
                         "The model file 'abnormalevent.h5' was not found.\n\n"
                         "Please train the model first using the 'Train Model' button.")
            self.status_label.config(text="● Error: Model not found", fg=ACCENT_RED)
            return

        FALLModel = load_model(model_path)

        video = cv2.VideoCapture(video_path)
        if not video.isOpened():
            ms.showerror("Error", f"Cannot open video:\n{video_path}")
            return

        font = cv2.FONT_HERSHEY_SIMPLEX
        green = (0, 255, 0)
        red = (0, 0, 255)
        line_type = cv2.LINE_AA
        i = 1

        while True:
            ret, frame = video.read()
            if not ret:
                break

            img = cv2.resize(frame, (img_cols, img_rows), fx=0, fy=0, interpolation=cv2.INTER_CUBIC)
            img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            img = np.array(img)

            X_img = img.reshape(-1, img_cols, img_rows, 1)
            X_img = X_img.astype('float32')
            X_img /= 255

            predicted = FALLModel.predict(X_img, verbose=0)

            if predicted[0][0] < 0.5:
                label = 1
            else:
                label = 0

            frame_num = int(i)
            label_text = ""
            color = (255, 255, 255)

            if label == 1:
                label_text = "⚠ SUSPICIOUS ACTIVITY DETECTED"
                color = red
                if self.result_label:
                    self.result_label.config(text="SUSPICIOUS", fg=ACCENT_RED)
                try:
                    from subprocess import Popen
                    Popen([PYTHON_EXE, os.path.join(SCRIPT_DIR, "mail.py")])
                except:
                    pass
            else:
                label_text = "✓ Normal Activity"
                color = green
                if self.result_label:
                    self.result_label.config(text="NORMAL", fg=ACCENT_GREEN)

            if self.frame_count_label:
                self.frame_count_label.config(text=str(frame_num))

            frame = cv2.putText(frame, f"Frame: {frame_num}", (5, 30),
                                fontFace=font, fontScale=1, color=color, lineType=line_type)
            frame = cv2.putText(frame, f"Label: {label_text}", (5, 60),
                                fontFace=font, fontScale=1, color=color, lineType=line_type)

            i += 1
            cv2.imshow('Suspicious Activity Detection — Live Analysis', frame)
            if cv2.waitKey(30) == 27:
                break

        video.release()
        cv2.destroyAllWindows()
        self.status_label.config(text="● Analysis complete", fg=ACCENT_GREEN)


if __name__ == "__main__":
    DetectionDashboard()
