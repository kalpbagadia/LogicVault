class Player:
    """Stores the player's details and game score."""

    def __init__(self, name):
        self.name = name
        self.penalties = 0
        self.escape_time = 0

    def add_penalty(self, seconds=10):
        self.penalties += seconds
