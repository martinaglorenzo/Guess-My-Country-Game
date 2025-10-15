# ============================================
# gui_functions.py - GUI helper functions
# ============================================
import tkinter as tk
from tkinter import messagebox

APP_TITLE = "Guess My Country 2 - GUI"
BG = "#0f172a"          # slate-900
FG = "#e2e8f0"          # slate-200
ACCENT = "#38bdf8"      # sky-400
GOOD = "#22c55e"        # green-500
BAD = "#ef4444"         # red-500

def create_window():
    """Create and configure the main window
    Returns: window object
    """
    win = tk.Tk()
    win.title(APP_TITLE)
    win.configure(bg=BG)
    win.geometry("720x520")
    try:
        win.iconbitmap("assets/icon.ico")
    except Exception:
        pass
    return win

def show_message(title, message):
    """Display a popup message box
    Used for win/lose messages
    """
    messagebox.showinfo(title, message)

def update_lives_display(label, lives, use_hearts=True):
    """Update the lives counter text/label
    Can show as number or hearts
    """
    if use_hearts:
        hearts = " ".join(["<3"] * max(0, lives)) if lives > 0 else "—"
        label.config(text=f"Lives: {hearts}")
    else:
        label.config(text=f"Lives: {lives}")

def disable_letter_button(button):
    """Disable a button after it's been clicked"""
    button.config(state="disabled", disabledforeground="#94a3b8")

def make_status(label, text, good=None):
    """Colorful status helper"""
    if good is True:
        label.config(text=text, fg=GOOD)
    elif good is False:
        label.config(text=text, fg=BAD)
    else:
        label.config(text=text, fg=ACCENT)