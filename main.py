import time
from player import Player
from game_rooms import play_prime_door, play_fibonacci_lock, play_triangle_gate, play_secret_file
from leaderboard import load_scores, save_score, show_leaderboard

def play_game():
    name = input("Enter your name (or type 'quit' to return): ").strip()
    if name.lower() == "quit":
        print("Returning to the main menu.")
        return
    while not name:
        print("Name cannot be empty.")
        name = input("Enter your name (or type 'quit' to return): ").strip()
        if name.lower() == "quit":
            print("Returning to the main menu.")
            return

    player = Player(name)
    print(f"\nWelcome to LogicVault, {player.name}!")
    print("Solve all four rooms to escape. Type 'quit' at any prompt to leave.")
    start_time = time.time()

    rooms = [
        play_prime_door,
        play_fibonacci_lock,
        play_triangle_gate,
        play_secret_file
    ]

    for room in rooms:
        result = room(player)
        if result is False:
            print("Game abandoned. No score saved.")
            return

    elapsed = int(time.time() - start_time)
    player.escape_time = elapsed + player.penalties
    print("\nYou escaped!")
    print(f"Time: {elapsed} s  Penalty: {player.penalties} s  Escape time: {player.escape_time} s")

    save_score(player)

def main():
    while True:
        print("\n===== LOGICVAULT =====")
        print("1. Start game")
        print("2. View leaderboard")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()

        if choice.lower() == "quit":
            print("Thanks for playing LogicVault!")
            break
        elif choice == "1":
            play_game()
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print("Thanks for playing LogicVault!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
