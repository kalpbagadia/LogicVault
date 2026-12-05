# LogicVault — A Text-Based Challenge System Using Python

LogicVault is a four-room text adventure. Solve each puzzle in order, escape as quickly as possible, and try to reach the top five on the leaderboard.

## Features
- Prime Door: find the next prime number
- Fibonacci Lock: complete a randomly varied Fibonacci-style sequence
- Triangle Gate: choose the right-angled triangle
- Secret File: find the word appearing exactly three times in a generated clue file
- 10-second penalty for each wrong or invalid answer
- Type `quit` at any room prompt to abandon the game without saving a score
- CSV leaderboard keeps the five fastest escape times and dates

## Run
Python 3.9+ is recommended. No external packages are needed.

```bash
python main.py
```

## Project files
- `main.py` — menu, timer, and game flow
- `player.py` — Player class
- `game_rooms.py` — puzzle functions and clue-file generation
- `leaderboard.py` — CSV score storage and top-five display
- `clues.txt` — clue file used/generated for Room 4
- `leaderboard.csv` — sample leaderboard data
- `screenshots/` — illustrative sample screenshots

## Game rules
The timer starts after the player enters their name. Each wrong or invalid room answer adds 10 seconds. Escape time equals elapsed time plus penalties. Abandoned games do not save a score.

## Notes
The Room 4 clue file is generated for each play, with exactly one word appearing three times. A new clue file is written when Room 4 begins. The leaderboard stores at most the five fastest scores.

## Screenshots
Included screenshots are illustrative examples. Capture your own screenshots from a real game run if your assignment requires execution evidence.
