# ============================================
# game_logic.py - Core game functions
# ============================================
import os
import sys
import random
from datetime import datetime

DATA_DIR_NAME = "data"
COUNTRIES_FILE = "countries.txt"
LOG_FILE = "game_log.txt"

def resource_path(*rel_parts):
    """
    Return an absolute path to resource, works for dev and PyInstaller.
    """
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, *rel_parts)

def load_countries(filename=None):
    """Load countries from file and return as a list"""
    if filename is None:
        filename = resource_path(DATA_DIR_NAME, COUNTRIES_FILE)
    countries = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                name = line.strip()
                if name:
                    countries.append(name.upper())
    except FileNotFoundError:
        # Fallback to a minimal list if file is missing
        countries = ["SPAIN", "FRANCE", "ITALY", "GERMANY", "PORTUGAL"]
    return countries

def choose_random_country(countries_list):
    """Select and return a random country"""
    return random.choice(countries_list)

def get_hidden_word(country, guessed_letters):
    """Return the country with unguessed letters as underscores
    Example: 'BR_Z_L' if guessed B, R, Z, L
    """
    display = []
    for ch in country:
        if not ch.isalpha():
            display.append(ch)  # keep spaces or hyphens
        elif ch.upper() in guessed_letters:
            display.append(ch.upper())
        else:
            display.append("_")
    return "".join(display)

def check_letter(letter, country):
    """Check if the letter is in the country name
    Returns: True if correct, False if wrong
    """
    letter = letter.upper()
    return letter in country.upper()

def check_win(country, guessed_letters):
    """Check if all letters have been guessed
    Returns: True if won, False otherwise
    """
    for ch in country:
        if ch.isalpha() and ch.upper() not in guessed_letters:
            return False
    return True

def log_game(country, won, attempts_used, log_path=None):
    """Save game result to log file"""
    if log_path is None:
        log_path = resource_path(DATA_DIR_NAME, LOG_FILE)
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, "a", encoding="utf-8") as f:
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{ts}\t{country}\t{'WIN' if won else 'LOSS'}\tATTEMPTS_USED={attempts_used}\n")