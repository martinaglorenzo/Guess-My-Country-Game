# ============================================
# main.py - Main game code (safe version)
# ============================================
import string
import tkinter as tk
from gui_functions import (
    create_window,
    show_message,
    update_lives_display,
    disable_letter_button,
    make_status,
    BG,
    FG,
    ACCENT,
)
from game_logic import (
    load_countries,
    choose_random_country,
    get_hidden_word,
    check_letter,
    check_win,
    log_game,
)

# Global state
window = None
country = ""
guessed_letters = set()
lives = 6
letter_buttons = {}
word_var = None
lives_label = None
status_label = None
guessed_label = None
length_label = None


def start_new_game():
    """Initialize a new game - reset all variables and display"""
    global country, guessed_letters, lives, letter_buttons
    countries = load_countries()
    country = choose_random_country(countries)
    guessed_letters = set()
    lives = 6

    # Reset UI safely
    if word_var is not None:
        word_var.set(get_hidden_word(country, guessed_letters))
    if lives_label is not None:
        update_lives_display(lives_label, lives, use_hearts=True)
    if status_label is not None:
        status_label.config(text="New game started. Good luck!", fg=ACCENT)
    if guessed_label is not None:
        guessed_label.config(text="Already guessed: -")
    if length_label is not None:
        length_label.config(
            text=f"Country has {sum(1 for c in country if c.isalpha())} letters"
        )

    # Re-enable all letter buttons
    for btn in letter_buttons.values():
        btn.config(state="normal")


def handle_guess(letter):
    """Process when player guesses a letter"""
    global lives
    letter = letter.upper()
    if letter in guessed_letters:
        make_status(status_label, f"You already tried '{letter}'.", good=None)
        return

    guessed_letters.add(letter)
    if check_letter(letter, country):
        make_status(status_label, f"Correct! '{letter}' is in the country.", good=True)
    else:
        lives -= 1
        make_status(status_label, f"Wrong! '{letter}' is not in the country.", good=False)

    # Update displays
    if word_var is not None:
        word_var.set(get_hidden_word(country, guessed_letters))
    if lives_label is not None:
        update_lives_display(lives_label, lives, use_hearts=True)
    if guessed_label is not None:
        guessed_label.config(
            text=f"Already guessed: {', '.join(sorted(guessed_letters))}"
        )

    # Disable button if present
    if letter in letter_buttons:
        disable_letter_button(letter_buttons[letter])

    # Check end conditions
    if check_win(country, guessed_letters):
        show_message("You win!", f"You guessed it! The country was: {country.title()}")
        attempts_used = sum(1 for l in guessed_letters if l.isalpha())
        log_game(country, True, attempts_used)
        start_new_game()
    elif lives <= 0:
        show_message("You lose!", f"Out of lives! The country was: {country.title()}")
        attempts_used = sum(1 for l in guessed_letters if l.isalpha())
        log_game(country, False, attempts_used)
        start_new_game()


def build_keyboard(frame):
    """Create A-Z letter buttons"""
    global letter_buttons
    letter_buttons = {}
    letters = list(string.ascii_uppercase)
    rows = [letters[i : i + 9] for i in range(0, 26, 9)]
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            btn = tk.Button(
                frame,
                text=ch,
                width=3,
                height=1,
                bg="#1e293b",
                fg=FG,
                activebackground="#334155",
                activeforeground=FG,
                relief="raised",
                bd=2,
                font=("Segoe UI", 12, "bold"),
                command=lambda x=ch: handle_guess(x),
            )
            btn.grid(row=r, column=c, padx=4, pady=4)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#334155"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#1e293b"))
            letter_buttons[ch] = btn


def restart_game():
    """Restart button handler"""
    start_new_game()


def main():
    """Main function - set up GUI and start game"""
    global window, word_var, lives_label, status_label, guessed_label, length_label
    window = create_window()

    # Title
    title = tk.Label(
        window, text="Guess My Country", bg=BG, fg=FG, font=("Segoe UI", 24, "bold")
    )
    title.pack(pady=(16, 8))

    # Word display
    word_var = tk.StringVar()
    word_label = tk.Label(
        window, textvariable=word_var, bg=BG, fg=FG, font=("Consolas", 28, "bold")
    )
    word_label.pack(pady=(8, 8))

    # Info row
    info_frame = tk.Frame(window, bg=BG)
    info_frame.pack(pady=(4, 4))

    lives_label = tk.Label(info_frame, text="", bg=BG, fg=FG, font=("Segoe UI", 14, "bold"))
    lives_label.grid(row=0, column=0, padx=10)

    length_label = tk.Label(info_frame, text="", bg=BG, fg="#cbd5e1", font=("Segoe UI", 12))
    length_label.grid(row=0, column=1, padx=10)

    # Status
    status_label = tk.Label(window, text="", bg=BG, fg=ACCENT, font=("Segoe UI", 12, "italic"))
    status_label.pack(pady=(4, 4))

    # ✅ Guessed letters label
    guessed_label = tk.Label(window, text="Already guessed: -", bg=BG, fg="#cbd5e1", font=("Segoe UI", 11))
    guessed_label.pack(pady=(0, 8))

    # Keyboard
    kb_frame = tk.Frame(window, bg=BG)
    kb_frame.pack(pady=(8, 8))
    build_keyboard(kb_frame)

    # Bottom bar
    bottom = tk.Frame(window, bg=BG)
    bottom.pack(pady=(12, 16))

    restart = tk.Button(
        bottom,
        text="Restart",
        command=restart_game,
        bg="#0ea5e9",
        fg="white",
        activebackground="#0284c7",
        font=("Segoe UI", 12, "bold"),
        padx=12,
        pady=6,
        relief="flat",
    )
    restart.grid(row=0, column=0, padx=8)

    quitbtn = tk.Button(
        bottom,
        text="Quit",
        command=window.destroy,
        bg="#ef4444",
        fg="white",
        activebackground="#dc2626",
        font=("Segoe UI", 12, "bold"),
        padx=12,
        pady=6,
        relief="flat",
    )
    quitbtn.grid(row=0, column=1, padx=8)

    # Begin
    start_new_game()
    window.mainloop()


# Run the game
if __name__ == "__main__":
    main()
