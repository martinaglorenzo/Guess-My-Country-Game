# Guess My Country 2 - GUI

A polished Tkinter remake of "Guess my Country" (hangman style without a drawing). Includes all core requirements plus several Level 1 visual features.

## Features
- Core: README, GUI window, at least one button (A-Z grid), lives counter, custom background color, win/lose popups, restart game.
- Level 1 (visual): A-Z letter buttons (disable after use), guessed letters display, lives as hearts, status messages ("Correct!" / "Wrong!"), country length hint, custom fonts/colors, hover effects.
- Logging: Results saved to data/game_log.txt.

## Run (dev)
```
python main.py
```

## Build (PyInstaller)
```
pyinstaller --onefile --windowed main.py
pyinstaller --onefile --windowed --icon=assets/icon.ico --name="GuessMyCountry" main.py
# Windows add-data
pyinstaller --onefile --windowed --icon=assets/icon.ico --add-data "data/countries.txt;data" --name="GuessMyCountry" main.py
# Mac/Linux add-data
pyinstaller --onefile --windowed --icon=assets/icon.ico --add-data "data/countries.txt:data" --name="GuessMyCountry" main.py
```