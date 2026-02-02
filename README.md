# Rock Paper Scissors (CLI)

A simple command-line Rock-Paper-Scissors game written in Python. Choose between single-player (vs computer) or two-player (local) modes.

---

## ✅ Features

- Single-player (1 vs Computer)
- Two-player (1 vs 1) on the same machine
- Simple numeric menu and choices (1 = Rock, 2 = Paper, 3 = Scissors)
- Cross-platform clear-screen support (Windows / POSIX)

---

## ⚙️ Requirements

- Python 3.x

---

## ▶️ How to run

From the project folder, run:

```bash
python3 main.py
```

Follow the on-screen menu:

- At the main menu type `1` to play vs computer
- Type `2` to play 1 vs 1 locally
- Type `3` to quit

When prompted for a choice, type `1`, `2`, or `3` for Rock, Paper or Scissors respectively.

After a single-player round you will be asked whether you want to play again (`Y/n`) — type `n` to return to the menu.

---

## ℹ️ Notes & Troubleshooting

- The program calls `clear_screen()` at the start of each round. Because of that, the results (win/lose/draw) may disappear quickly when the next round begins. If you'd like to see results before continuing, you can add a short pause (for example, `input('Press Enter to continue...')`) after the result is printed.

- In `single_player()` there is an unreachable `print('Invalid choice. Try again')` placed after a `continue` statement; you may want to move it before `continue` so it is actually shown.

- Use Ctrl+C to force-quit if needed.

---

## Contributing

Feel free to open issues or submit improvements. Small suggestions:

- Add a "play again" prompt for two-player mode
- Add better input validation and friendly error messages
- Add scoring and game history

---

Enjoy the game! 🎮
