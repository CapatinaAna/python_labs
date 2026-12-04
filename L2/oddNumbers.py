from helpers import read_integer_in_range, ask_to_continue

MAX_LIMIT = 10000


class OddNumbersGenerator:
    """Generează numere impare."""

    def get_odd_numbers_up_to(self, limit):
        return list(range(1, limit + 1, 2))


def run():
    generator = OddNumbersGenerator()

    while True:
        n = read_integer_in_range("Introdu n: ", 1, MAX_LIMIT)
        odd_numbers = generator.get_odd_numbers_up_to(n)

        text = ", ".join(map(str, odd_numbers))
        print(f"Numerele impare până la {n}: {text}")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()