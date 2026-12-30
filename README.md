<a href="https://jahidulsh.github.io/#game-hive"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/desk-dark.webp"><img src="docs/desk-light.webp" alt="A small hand-held console that shows a Brick Buster game" width="100%"></picture></a>

# The Game Hive

Five desktop games in one launcher, with player records, leaderboards and statistics saved in MySQL.

Team university project (SDP-200, BUBT), team of 5.

**My part (Md. Jahidul Islam Shihab):** I developed games and built the MySQL database.

## Games

| Game | File | What you do |
| :-- | :-- | :-- |
| Brick Buster | `brickbuster10.py` | Break the bricks across five levels |
| Hangman | `hangman10.py` | Guess the word from `words.json` |
| Maze | `Maze10.py` | Find the way out for points |
| Tic-Tac-Toe | `tic_tac_toe10.py` | Play a friend or the bot |
| Trapper | `Trapper10.py` | Place walls and survive |

`interface10.py` is the main menu. `Leaderboard.py` and `Statistics.py` show the results.

## Built with

Python, Pygame and MySQL

## Run it on Windows

1. Start MySQL (for example in XAMPP) and import `database/schema.sql`. The games expect the user `root` with an empty password.
2. Install the packages and open the main menu:

```powershell
pip install -r requirements.txt
python interface10.py
```
