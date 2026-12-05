"""Puzzle-room functions used by LogicVault."""

import random
from pathlib import Path
from collections import Counter

CLUE_FILE = "clues.txt"

def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True

def next_prime(number):
    candidate = number + 1
    while not is_prime(candidate):
        candidate += 1
    return candidate

def _ask_until_correct(prompt, answer, player, normalize=None):
    while True:
        response = input(prompt).strip()
        if response.lower() == "quit":
            return False
        try:
            submitted = normalize(response) if normalize else response
        except (ValueError, TypeError):
            submitted = None
        if submitted == answer:
            print("Door opened!")
            return True
        player.add_penalty(10)
        print("Wrong or invalid answer. 10-second penalty. Try again, or type 'quit'.")

def play_prime_door(player):
    number = random.randint(10, 50)
    answer = next_prime(number)
    print(f"\nROOM 1: Enter the next prime number after {number}.")
    return _ask_until_correct(">> ", answer, player, int)

def play_fibonacci_lock(player):
    # Random starting pair ensures a different sequence between games.
    first, second = random.choice([(1, 1), (1, 2), (2, 3), (3, 5), (4, 6)])
    sequence = [first, second]
    for _ in range(4):
        sequence.append(sequence[-1] + sequence[-2])
    answer = sequence[-1] + sequence[-2]
    prompt = "ROOM 2: " + ", ".join(str(value) for value in sequence) + ", ?"
    print("\n" + prompt)
    return _ask_until_correct(">> ", answer, player, int)

def _is_right_triangle(sides):
    a, b, c = sorted(sides)
    return a > 0 and a*a + b*b == c*c

def play_triangle_gate(player):
    right_options = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)]
    wrong_options = [(2, 3, 4), (5, 5, 5), (4, 5, 6), (3, 5, 7), (6, 7, 9)]
    correct = random.choice(right_options)
    distractors = random.sample(wrong_options, 2)
    options = [correct] + distractors
    random.shuffle(options)
    labels = ["A", "B", "C"]
    correct_label = labels[options.index(correct)]

    print("\nROOM 3: Which set of sides forms a right-angled triangle?")
    for label, sides in zip(labels, options):
        print(f"{label}. {sides}")
    return _ask_until_correct(">> ", correct_label, player, lambda value: value.upper())

def _create_clue_file():
    # Exactly one word occurs three times; all other words occur fewer than three times.
    answer = random.choice(["lantern", "compass", "cipher", "planet", "silver", "garden"])
    words = [answer] * 3
    pool = ["door", "map", "clock", "river", "stone", "cloud", "paper", "window",
            "bridge", "music", "forest", "pencil", "orange", "button", "ticket"]
    random.shuffle(pool)
    for word in pool[:12]:
        words.extend([word] * random.choice([1, 2]))
    random.shuffle(words)
    Path(CLUE_FILE).write_text(" ".join(words), encoding="utf-8")
    return answer

def play_secret_file(player):
    print("\nROOM 4: Secret File")
    try:
        answer = _create_clue_file()
        content = Path(CLUE_FILE).read_text(encoding="utf-8")
    except OSError as error:
        print(f"Could not read or create the clue file: {error}")
        return False

    words = content.lower().split()
    counts = Counter(words)
    print(f"The clue file contains: {content}")
    print("Which word appears exactly three times?")
    return _ask_until_correct(">> ", answer, player, lambda value: value.lower())
