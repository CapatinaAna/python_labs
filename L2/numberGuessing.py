import random

from helpers import read_integer_in_range, ask_to_continue

MIN_NUMBER = 1
MAX_NUMBER = 20
MAX_ATTEMPTS = 5


class NumberGuessingGame:
    """Jocul de ghicit un număr."""

    def __init__(self, minimum, maximum, max_attempts):
        self.minimum = minimum
        self.maximum = maximum
        self.max_attempts = max_attempts
        self.secret_number = random.randint(minimum, maximum)

    def is_correct(self, guess):
        return guess == self.secret_number

    def get_feedback(self, guess):
        if guess > self.secret_number:
            return "Prea mare"
        elif guess < self.secret_number:
            return "Prea mic"
        else:
            return "Corect!"


def play_round():
    """Joacă o rundă completă."""
    game = NumberGuessingGame(MIN_NUMBER, MAX_NUMBER, MAX_ATTEMPTS)
    print(f"Am ales un număr între {game.minimum} și {game.maximum}.")
    print(f"Ai {game.max_attempts} încercări.")

    for attempt in range(1, game.max_attempts + 1):
        message = f"Încercarea {attempt}/{game.max_attempts}: "
        guess = read_integer_in_range(message, game.minimum, game.maximum)

        print(game.get_feedback(guess))

        if game.is_correct(guess):
            print(f"Bravo! Ai ghicit din {attempt} încercări.")
            return

    print(f"Ai pierdut. Numărul era {game.secret_number}.")


def run():
    while True:
        play_round()

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()