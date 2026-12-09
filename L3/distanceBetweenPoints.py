import math

from helpers import read_float, ask_to_continue

MAX_COORDINATE = 1000000


def distance(x1, y1, x2, y2):
    """Calculează distanța euclidiană dintre (x1, y1) și (x2, y2)."""
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def read_coordinate(message):
    """Citește o coordonată (poate fi negativă sau cu zecimale)."""
    return read_float(message, -MAX_COORDINATE, MAX_COORDINATE)


def run():
    while True:
        x1 = read_coordinate("Introdu x1: ")
        y1 = read_coordinate("Introdu y1: ")
        x2 = read_coordinate("Introdu x2: ")
        y2 = read_coordinate("Introdu y2: ")

        result = distance(x1, y1, x2, y2)
        print(f"Distanța dintre ({x1}, {y1}) și ({x2}, {y2}) este {result:.2f}")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()