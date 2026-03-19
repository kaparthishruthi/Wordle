# 🟩 Wordle Ultimate

## Run the game
```
python wordle_ultimate.py
```
Requires Python 3.7+ — Tkinter is included with standard Python. No extra installs needed.

## How to Play
- Guess the hidden word in 6 attempts
- Type letters with your keyboard (it always works) or click the on-screen keyboard
- Press ENTER to submit, BACKSPACE to delete

## Color feedback
| Color | Meaning |
|-------|---------|
| 🟩 Green | Correct letter, correct position |
| 🟨 Yellow | Letter is in the word, wrong position |
| ⬛ Grey | Letter is not in the word |

## Features
- Physical keyboard always works — type immediately, no clicking needed
- Tile flip animation on submit, shake on invalid, bounce on win
- 4, 5, or 6 letter word modes
- Easy and Hard word difficulty pools
- Daily mode (same word for all players each day)
- Hard Mode rule (must reuse all revealed hints)
- Statistics with win rate, streak, guess distribution chart
- Local leaderboard for multiple players with medals
- Hint system (1 per game, reveals a letter position)
- Share emoji grid to clipboard
- Word definition shown after each game
- Dark and Light themes, High Contrast mode
- Font size adjustment (Small / Medium / Large)
- Full in-app How to Play guide
- All settings and stats saved between sessions

## Data file
Stats, settings, and leaderboard saved to:
~/.wordle_ultimate_data.json
Delete this file to reset everything.
