from helpers import read_integer, ask_to_continue


class NumberChecker:
    """Verifică proprietăți ale unui număr."""

    def is_even(self, number):
        return number % 2 == 0


def run():
    checker = NumberChecker()

    while True:
        number = read_integer("Introdu un număr întreg: ")

        if checker.is_even(number):
            print(f"{number} este par.")
        else:
            print(f"{number} este impar.")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()