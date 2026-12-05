# LogicVault — Mini Project Report

## Objective
Build a text-based Python challenge game with four puzzle rooms, a timer, penalties, and a persistent top-five leaderboard.

## Modules and concepts
- `main.py`: menu, loops, conditional branching, timer, game orchestration
- `player.py`: Player class with name, penalties, and escape time
- `game_rooms.py`: four room functions, random puzzle generation, clue-file handling
- `leaderboard.py`: CSV file reading/writing, date recording, score sorting
- Standard library modules: `random`, `time`, `datetime`, `csv`, `pathlib`, and `collections`

## Room descriptions
1. Prime Door: calculate the next prime number after a random integer.
2. Fibonacci Lock: complete a sequence generated from a randomly selected starting pair.
3. Triangle Gate: select the only right-angled triangle among three options.
4. Secret File: identify the unique word that occurs exactly three times in the clue text.

## Scoring
Every incorrect or invalid answer adds 10 seconds. Escape time is elapsed time plus penalties. Typing `quit` during a room ends the game without saving a score.

## Testing checklist
- Correct answer in each room
- Wrong answer adds 10 seconds and allows another attempt
- Non-numeric answers in numeric rooms are handled
- Quit at each room; verify no score is saved
- Leaderboard missing/empty file
- Leaderboard sorted and limited to five entries
- Clue file is generated and the target word occurs exactly three times
