from helpers import read_integer_in_range, ask_to_continue

MAX_LIMIT = 10000


class MultiplesFinder:
    """Găsește multiplii unui număr."""

    def __init__(self, number):
        self.number = number

    def find_multiples_below(self, limit):
        return list(range(self.number, limit, self.number))


def run():
    while True:
        x = read_integer_in_range("Introdu x: ", 1, MAX_LIMIT)
        y = read_integer_in_range("Introdu y: ", 1, MAX_LIMIT)

        finder = MultiplesFinder(x)
        multiples = finder.find_multiples_below(y)

        if multiples:
            text = ", ".join(map(str, multiples))
            print(f"Multiplii lui {x} mai mici decât {y}: {text}")
        else:
            print(f"{x} nu are multipli mai mici decât {y}.")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()